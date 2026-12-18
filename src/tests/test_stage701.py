"""Stage 701: native CLASS strings and structured loop control."""
import re
import shutil
import subprocess
import sys
from types import SimpleNamespace

import pytest
from d64dbase import compile_dbase_to_assembly, parse_dbase_statements, evaluate_dbase_statements
from d64dbase.compiler import DBaseCompilerError, DBaseClassDefinition
from d64dbase.derived_class_abi import DerivedMethodEmitter, runtime_string_support
from dbase_size_optimizer import optimize_dbase_size_assembly

CLASS_WHILE = '''CLASS TString OF TObject
    PUBLIC Text = ""
    PUBLIC Counter = 0
    PROCEDURE __ini__(AString)
        LOCAL Zeichen
        Text = ""
        Counter = 0
        DO WHILE .T.
            Zeichen = $(AString, Counter + 1, 1)
            IF Zeichen == ""
                EXIT
            ENDIF
            Text = Text + Zeichen
            Counter = Counter + 1
        ENDDO
        RETURN
ENDCLASS
'''
CLASS_FOR = '''CLASS TString OF TObject
    PUBLIC Text = ""
    PUBLIC Counter = 0
    PROCEDURE __ini__(AString)
        LOCAL Zeichen = ""
        FOR i = 1 TO LEN(AString)
            Zeichen = $(AString, i, 1)
            Text = Text + Zeichen
            Counter = Counter + 1
        NEXT i
        RETURN
ENDCLASS
'''
MAIN_WHILE = '''c = "Hallo Welt"
i = 0
s = ""
DO WHILE i < LEN(c)
    i = i + 1
    s = s + $(c, i, 1)
ENDDO
? s
? i
'''
MAIN_FOR = '''s = 0
FOR i = 5 TO 1 STEP -1
    IF i == 4
        LOOP
    ENDIF
    IF i == 2
        EXIT
    ENDIF
    s = s + i
NEXT i
? s
'''
MAIN_ROUTINE = '''FUNCTION Count(s)
    n = 0
    DO WHILE n < LEN(s)
        n = n + 1
    ENDDO
    RETURN n
? Count("Hallo")
'''
TRAILER = 'obj = new TString("Hallo")\n? obj.Text\n? obj.Counter\nobj.Free()\n'

@pytest.mark.parametrize('src,expected', [(MAIN_WHILE,'Hallo Welt\r\n10\r\n'),(MAIN_FOR,'8\r\n'),(MAIN_ROUTINE,'5\r\n'),('n=0\nfor i=1 to 3 step 0\nn=n+1\nnext\n? n\n','0\r\n'),('n=0\nfor i=1 to 3\nfor j=1 to 4\nif j==2\nexit\nendif\nn=n+1\nnext j\nnext i\n? n\n','3\r\n')])
def test_python_evaluator(src, expected):
    assert evaluate_dbase_statements(parse_dbase_statements(src)) == expected

@pytest.fixture(scope='module')
def linker():
    from test_stage605_link import _load_pe_linker
    return _load_pe_linker()

@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('source',[MAIN_WHILE,MAIN_FOR,MAIN_ROUTINE,CLASS_WHILE+TRAILER,CLASS_FOR+TRAILER])
def test_real_coff_pe(target,source,linker):
    raw=compile_dbase_to_assembly(source,target=target).assembly
    for level in ('O0','O3'):
        asm=optimize_dbase_size_assembly(raw,level=level).assembly
        obj=linker['assemble_'+target+'_object_source'](asm)
        suffix=target[-2:]
        data=linker['write_coff'+suffix+'_object'](obj)
        result=linker['link_coff'+suffix+'_objects']((data,),entry_symbol='_start',gui=True)
        assert result.executable[:2]==b'MZ'
    if 'CLASS TString' in source:
        assert 'call __dbase_cls_substring' in raw
        assert 'call __dbase_cls_api_LocalFree' in raw
        if 'LEN(AString)' in source: assert 'call __dbase_cls_strlen' in raw
        else: assert 'call __dbase_cls_strcmp' in raw

@pytest.mark.parametrize('src',['EXIT\n','LOOP\n','DO WHILE .T.\n? 1\n','FOR i=1 TO 2\nNEXT j\n','ENDDO\n'])
def test_reject_invalid_loops(src):
    with pytest.raises(DBaseCompilerError): compile_dbase_to_assembly(src)

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_helpers_not_added_to_old_class(target):
    src='CLASS TSimple OF TObject\nPUBLIC Text = ""\nPROCEDURE __ini__(s)\nText = s\nRETURN\nENDCLASS\n'
    asm=compile_dbase_to_assembly(src,target=target,source_kind='library').assembly
    assert '__dbase_cls_substring:' not in asm
    assert '__dbase_cls_strcmp:' not in asm
    assert '__dbase_cls_strlen:' not in asm

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_exception_backend_with_constructor(target):
    extra='''CLASS TWorker OF TObject
PROCEDURE Test()
TRY
    RETURN
FINALLY
    ? "done"
ENDTRY
RETURN
ENDCLASS
'''
    asm=compile_dbase_to_assembly(CLASS_WHILE+extra+TRAILER,target=target).assembly
    assert 'call __dbase_cls_substring' in asm
    assert 'call __dbase_cls_strcmp' in asm

@pytest.mark.skipif(sys.platform!='linux' or not shutil.which('gcc') or __import__('platform').machine() not in ('x86_64','AMD64'),reason='native Linux x86-64/GCC harness unavailable')
@pytest.mark.parametrize('source',[CLASS_WHILE,CLASS_FOR])
def test_native_win64_method_with_mocked_win32_heap(source,tmp_path):
    # Execute generated x86-64 method instructions using Microsoft ABI.
    cls=next(x for x in parse_dbase_statements(source) if isinstance(x,DBaseClassDefinition))
    classes={'tstring':cls,'tobject':SimpleNamespace(name='TObject',parent='',properties=())}
    emitter=DerivedMethodEmitter(cls,cls.methods[0],target='pe64',prototypes={},filename='test.prg',classes=classes)
    text,data,uses_strings=emitter.compile()
    assert uses_strings
    _,helpers,helper_data=runtime_string_support(True,('strlen','strcmp','substring'))
    lines=['.intel_syntax noprefix','.text','.globl __dbase_cls_tstring___ini__']
    for line in [*text,*helpers]:
        lines.append(re.sub(r'^(\s*mov\s+\w+,\s*)(__dbase_\w+)$',r'\1OFFSET FLAT:\2',line))
    lines.append('.data')
    for line in [*data,*helper_data]:
        lines.append(re.sub(r'^\s*db\s+','.byte ',line))
    lines.append('.section .note.GNU-stack,"",@progbits')
    (tmp_path/'method.S').write_text('\n'.join(lines)+'\n')
    (tmp_path/'harness.c').write_text(r'''
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
#define MS __attribute__((ms_abi))
static int alive;
MS void *__dbase_cls_api_LocalAlloc(int flags, size_t size) { (void)flags; void *p=calloc(1,size); if(p) alive++; return p; }
MS void *__dbase_cls_api_LocalFree(void *p) { if(p){ alive--; free(p); } return NULL; }
MS int __dbase_cls_api_lstrlenA(const char *p) { return p ? (int)strlen(p):0; }
MS char *__dbase_cls_api_lstrcpyA(char *a,const char*b) { return strcpy(a,b); }
MS char *__dbase_cls_api_lstrcatA(char *a,const char*b) { return strcat(a,b); }
struct Object { void *vmt; char *text; uintptr_t owns; intptr_t counter; uintptr_t unused; };
extern MS void __dbase_cls_tstring___ini__(struct Object*, const char*);
int main(void) {
    const char *inputs[]={"Hallo Welt", "", "a", "a\xe4z", "abc  xyz"};
    for(int i=0;i<5;i++){
        struct Object o={0,"",0,0,0};
        __dbase_cls_tstring___ini__(&o,inputs[i]);
        assert(o.counter==(intptr_t)strlen(inputs[i]));
        assert(strcmp(o.text,inputs[i])==0);
        if(o.owns) __dbase_cls_api_LocalFree(o.text);
        assert(alive==0);
    }
    return 0;
}
''')
    exe=tmp_path/'harness'
    subprocess.run(['gcc','-O0','-no-pie',str(tmp_path/'method.S'),str(tmp_path/'harness.c'),'-o',str(exe)],check=True,capture_output=True,timeout=15)
    subprocess.run([str(exe)],check=True,capture_output=True,timeout=5)


def test_reject_loop_carried_type_change():
    with pytest.raises(DBaseCompilerError, match='Typ nicht wechseln'):
        compile_dbase_to_assembly('n=0\nDO WHILE n<3\nn="wrong"\nLOOP\nENDDO\n')


def test_reject_control_crossing_exception_region():
    with pytest.raises(DBaseCompilerError, match='LOOP/EXIT ueber TRY'):
        compile_dbase_to_assembly('DO WHILE .T.\nTRY\nEXIT\nFINALLY\n? "cleanup"\nENDTRY\nENDDO\n')
