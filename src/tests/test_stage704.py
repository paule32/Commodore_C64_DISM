"""Stage 704: counted string/native class boundary and nested TRY regression."""
import platform
import shutil
import subprocess
import sys
import pytest
from pathlib import Path
from d64dbase import compile_dbase_to_assembly
from dbase_size_optimizer import optimize_dbase_size_assembly
from test_stage702 import SOURCE, entry
from test_stage605_link import _load_pe_linker

CLASS = SOURCE.split('oString =')[0]
USER = CLASS + r'''TRY
    TRY
        SET DEBUG ON
        SET FORMAT TO SCREEN
        SET BACKGROUND TO 1, 14, 176
        oString = NEW TString("Eine Textzeile")
        ? oString.string + "\n"
        ? oString.length + "\n"
        ? "hihi\n"
        ? "halöo\n"
        THROW NEW Exception("Ein Fehler")
    CATCH (Exception e)
        ? e.Message
    ENDTRY
FINALLY
    ? "Das Ende"
ENDTRY
'''
OTHER = CLASS.replace('ENDCLASS', '''    PROCEDURE Change(s)
        string = s
        length = LEN(s)
        RETURN
ENDCLASS''') + '''c = "ab"
a = NEW TString(c)
? a.string
? a.length
a.string = "xy"
? a.string
a.Change("z")
? a.string
? a.length
b = NEW TString("")
? b.string
? b.length
? "tail"
'''

@pytest.fixture(scope='module')
def linker():
    return _load_pe_linker()


def compile_pe(linker, source, target, level):
    raw = compile_dbase_to_assembly(source, target=target).assembly
    asm = optimize_dbase_size_assembly(raw, level=level).assembly
    bits = target[-2:]
    obj = linker['assemble_'+target+'_object_source'](asm)
    data = linker['write_coff'+bits+'_object'](obj)
    return raw, linker['link_coff'+bits+'_objects']((data,), entry_symbol='_start', gui=True).executable


@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('level',['O0','O1','O2','O3'])
def test_user_nested_try_coff_pe(linker,target,level):
    raw, exe = compile_pe(linker,USER,target,level)
    assert exe[:2] == b'MZ'
    main = entry(raw)
    call = main.index('call __dbase_cls_tstring_create')
    assert 'mov byte ptr ['+('rax+rdx' if target=='pe64' else 'eax+edx')+'], 0' in main[:call]
    assert 'call __dbase_native_cstr_free' in main[call:]
    assert 'mov dword ptr [__dbase_exception_id], 0' in main
    if target=='pe32':
        assert 'call __dbase_exc_strlenA\n    add esp, 4' not in raw


@pytest.mark.parametrize('target',['pe32','pe64'])
def test_native_string_boundaries_without_exception(linker,target):
    raw, exe = compile_pe(linker,OTHER,target,'O0')
    assert exe[:2] == b'MZ'
    assert raw.count('call __dbase_native_cstr_free') == 4
    assert 'import __dbase_native_cstr_free,' in raw
    assert 'import __dbase_exc_free,' not in raw

# The real internal PE64 assembler and linker are used.  Map the linked image
# at its preferred VA in an isolated Linux child process; replace Windows IAT
# entries by Microsoft-ABI C stubs.  This executes _start, not just a method or
# a Python approximation, and checks the exact bytes delivered to DEBUG.
STUBS = r'''
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
#define MS __attribute__((ms_abi))
#define ZERO(name) MS int name(void) { return 0; }
MS int DBaseQtRuntimeStartup(const char *title,int w,int theme,int gui,void **buf){ *buf=calloc(1,96); return *buf != NULL; }
MS void DBaseQtRuntimeShutdown(void **buf){ free(*buf); *buf=NULL; }
ZERO(DBaseQtShowWindow) ZERO(DBaseQtProcessEvents)
MS int DBaseQtSetDebugVisible(int visible){return 0;}
ZERO(DBaseQtEnsureDefaultMenu) ZERO(DBaseQtShutdownRequested) ZERO(DBaseQtMarkProgramFinished)
ZERO(DBaseQtExec) ZERO(DBaseConsoleShutdown)
MS int DBaseQtFillBackground(int bg,int fg,int ch){assert(bg==1&&fg==14&&ch==176);return 1;}
MS void DBaseQtAppendDebug(const char *s,int n){assert(n>=0&&n<4096); if(n) fwrite(s,1,n,stdout);}
MS void DBaseConsoleWrite(const char *s,int n){abort();}
MS void DBaseQtRuntimeWrite(const char *s,int n,int over,int fmt,int *vis){assert(over==1||(over==-1&&fmt==1));DBaseQtAppendDebug(s,n);}
struct Binding {int *over,*fmt,*vis;}; static struct Binding *binding;
struct Text {uint32_t n,pad; const char *s;};
MS void DBaseQtBindOutputState(struct Binding *b){binding=b;}
MS void DBaseQtRuntimeWriteText(struct Text *t){assert(binding);DBaseQtRuntimeWrite(t->s,t->n,*binding->over,*binding->fmt,binding->vis);}
MS void *mock_malloc(size_t n){return malloc(n);}
MS void mock_free(void *p){free(p);}
MS void *mock_memcpy(void *d,const void *s,size_t n){return memcpy(d,s,n);}
MS int mock_memcmp(const void *a,const void*b,size_t n){return memcmp(a,b,n);}
MS char *_gcvt(double n,int digits,char *buf){snprintf(buf,96,"%.*g",digits,n);if(!strpbrk(buf,".eE"))strcat(buf,".");return buf;}
MS int lstrlenA(const char *p){return p?(int)strlen(p):0;}
MS char *lstrcpyA(char *a,const char*b){return strcpy(a,b);}
MS char *lstrcatA(char *a,const char*b){return strcat(a,b);}
MS void *LocalAlloc(int flags,size_t n){return calloc(1,n);}
MS void *LocalFree(void*p){free(p);return NULL;}
typedef MS void (*method)(void*);
struct Vmt {void *parent; char*name; uint64_t size; method init,done; void*table;};
MS void *jit_object_instance_new(struct Vmt *v){void **p=calloc(1,v->size&0x3fffffff); assert(p); *p=v; if(v->init)v->init(p); return p;}
MS void jit_object_free(void **p){if(p){struct Vmt*v=*p;if(v->done)v->done(p);free(p);}}
MS void jit_object_instance_free(void **p){jit_object_free(p);}
MS void ExitProcess(int status){fflush(stdout);_Exit(status);}
MS void unexpected(void){fputs("unexpected Win32 import executed\n",stderr);abort();}
'''

# Stage 715: compile the very same DLL implementation in the native mock.
# The Linux host executes generated PE64 with the Microsoft x64 ABI.
STUBS += r'''
#define D64QT5_API
#define D64_STAGE715_CALL MS
#define D64_STAGE715_STDCALL MS
#define D64_STAGE715_CONSOLE DBaseConsoleWrite
struct DBaseQtOutputBindings { const int *debugOverride; const int *formatScreen; int *debugVisible; };
''' + (Path(__file__).parent / 'd64qt5/d64_stage715_runtime.h').read_text() + '\n' + (Path(__file__).parent / 'd64qt5/d64_stage715_runtime_impl.h').read_text() + '\n'

LOADER = r'''
import ctypes as c, struct as s, sys
from pathlib import Path
p=Path(sys.argv[1]).read_bytes(); dll=c.CDLL(sys.argv[2]); libc=c.CDLL(None)
u16=lambda o:s.unpack_from('<H',p,o)[0]
u32=lambda o:s.unpack_from('<I',p,o)[0]
u64=lambda o:s.unpack_from('<Q',p,o)[0]
pe=u32(0x3c); opt=pe+24; assert u16(opt)==0x20b
base=u64(opt+24); size=u32(opt+56); entry=u32(opt+16)
libc.mmap.restype=c.c_void_p
libc.mmap.argtypes=[c.c_void_p,c.c_size_t,c.c_int,c.c_int,c.c_int,c.c_long]
addr=libc.mmap(base,size,7,0x100022,-1,0) # PRIVATE|ANON|FIXED_NOREPLACE
assert addr==base,(addr,base)
c.memmove(base,p,u32(opt+60))
sh=opt+u16(pe+20)
for i in range(u16(pe+6)):
    off=sh+i*40; va=u32(off+12); n=u32(off+16); raw=u32(off+20)
    if n:c.memmove(base+va,p[raw:raw+n],n)
read32=lambda a:c.c_uint32.from_address(base+a).value
read64=lambda a:c.c_uint64.from_address(base+a).value
imp=u32(opt+120)
while read32(imp) or read32(imp+12):
    names=read32(imp) or read32(imp+16); iat=read32(imp+16); j=0
    while read64(names+j*8):
        hint=read64(names+j*8); name=c.string_at(base+hint+2).decode('ascii')
        fn=getattr(dll,{'malloc':'mock_malloc','free':'mock_free','memcpy':'mock_memcpy','memcmp':'mock_memcmp'}.get(name,name),dll.unexpected)
        c.c_uint64.from_address(base+iat+j*8).value=c.cast(fn,c.c_void_p).value
        j+=1
    imp+=20
c.CFUNCTYPE(None)(base+entry)()
raise AssertionError('PE entry returned instead of ExitProcess')
'''

@pytest.fixture(scope='module')
def mock_dll(tmp_path_factory):
    if sys.platform!='linux' or platform.machine()!='x86_64' or not shutil.which('gcc'):
        pytest.skip('Linux x86-64/GCC test harness required')
    tmp=tmp_path_factory.mktemp('stage704_native')
    cfile=tmp/'mock.c'; cfile.write_text(STUBS)
    so=tmp/'mock.so'
    subprocess.run(['gcc','-shared','-fPIC','-O0',str(cfile),'-o',str(so)],check=True,capture_output=True,timeout=20)
    return so

@pytest.mark.parametrize('level',['O0','O1','O2','O3'])
@pytest.mark.parametrize('source,expected',[(USER,b'Eine Textzeile\n\r\n14\n\r\nhihi\n\r\nhal\xf6o\n\r\nEin Fehler\r\nDas Ende\r\n'),(OTHER,b'ab\r\n2\r\nxy\r\nz\r\n1\r\n\r\n0\r\ntail\r\n')])
def test_linked_pe64_execution(linker,mock_dll,tmp_path,level,source,expected):
    _,exe=compile_pe(linker,source,'pe64',level)
    file=tmp_path/'sample.exe';file.write_bytes(exe)
    result=subprocess.run([sys.executable,'-c',LOADER,str(file),str(mock_dll)],capture_output=True,timeout=10)
    assert result.returncode==0, (result.returncode,result.stdout,result.stderr)
    assert result.stdout==expected


@pytest.mark.parametrize('target,reg', [('pe32','ecx'),('pe64','rcx')])
def test_byte_cmp_opcode_and_labels(linker,target,reg):
    # Byte compare must not read the three bytes after a string terminator.
    asm=f'section .text\nentry _start\n_start:\n    cmp byte ptr [{reg}], 0\n    cmp byte ptr [{reg}-1], 46\nnext_byte:\n    ret\n'
    obj=linker['assemble_'+target+'_object_source'](asm)
    assert obj.code == bytes.fromhex('80 39 00 80 79 ff 2e c3')
    assert obj.symbols['next_byte']==7

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_symbolic_byte_cmp_relocation(linker,target):
    asm='section .text\nentry _start\n_start:\n    cmp byte ptr [byteval], 0\n    ret\nsection .data\nbyteval:\n    db 0, 1, 2, 3\n'
    obj=linker['assemble_'+target+'_object_source'](asm)
    assert obj.code == bytes.fromhex('80 3d 00 00 00 00 00 c3')
    assert len(obj.relocations)==1
    assert obj.relocations[0].relocation_type==(linker['IMAGE_REL_AMD64_REL32']+1 if target=='pe64' else linker['IMAGE_REL_I386_DIR32'])
