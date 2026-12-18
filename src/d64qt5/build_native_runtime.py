"""Direct native PE32 archive build (no MSYS shell or generated Makefile)."""
from pathlib import Path
import hashlib
import os
import subprocess
import tempfile

MODULES = ('jitObject', 'dbase_runtime_merged', 'args', 'error', 'exception',
           'print', 'locale', 'windows', 'qt5_embedded_misc')
CXX_FLAGS = ('-O1', '-m32', '-std=c++20', '-fPIC', '-DDLL_BUILD',
             '-DD64_QT5_EMBEDDED', '-nostdinc', '-fno-exceptions', '-fno-rtti',
             '-fno-threadsafe-statics', '-fno-builtin-memset', '-fno-builtin-memcpy',
             '-fno-builtin-memmove', '-fno-stack-protector', '-I.')
ASM_MODULES = (
    ('memory_nt32.asm', 'memory.o', ('-Ox', '-dD64_QT5_EMBEDDED=1',
     '-dDYNSTRING_MAGIC=0x44535452', '-dJIT_RUNTIME_ERROR=5', '-dJIT_RESOLVE_AUX=1')),
    ('setjmp32.asm', 'setjmp32.o', ()),
    ('pascal/inttostr.asm', 'pas_inttostr.o', ('-Ox', '-dJIT_PASCAL_RUNTIME_INTERNAL=1')),
    ('pascal/strtoint.asm', 'pas_strtoint.o', ('-Ox', '-dJIT_PASCAL_RUNTIME_INTERNAL=1')),
    ('pascal/cookie32.asm', 'pas_cookie32.o', ('-Ox',)),
)


def run(args, cwd, capture=False):
    return subprocess.run([str(x) for x in args], cwd=cwd, check=True,
                          capture_output=capture, text=True, errors='replace')


def build(runtime, archive, compiler, nm, ar, nasm, verify):
    runtime = runtime.resolve()
    archive = archive.resolve()
    machine = run([compiler, '-dumpmachine'], runtime, True).stdout.strip()
    if machine != 'i686-w64-mingw32':
        raise RuntimeError(f'MINGW32 erforderlich, gefunden: {machine}')
    source = runtime / 'jitObject.cc'
    header = runtime / 'jitObject.h'
    for path in (source, header):
        data = path.read_bytes()
        print(f'Stage 723: Quelle: {path}\n  SHA256: {hashlib.sha256(data).hexdigest()}', flush=True)
        if b'd64_native_vmt_inherit_abi' not in data:
            raise RuntimeError(f'Veraltete Runtime-Quelle: {path}; bitte Stage 723 vollstaendig uebernehmen.')
    if b'JIT_VMT_INHERITED_METHOD_FLAG' not in header.read_bytes() or b'jit_inherited_methods' not in source.read_bytes():
        raise RuntimeError('Runtime-Quelle ohne Stage-719-VMT-Vererbung; keine ABI-Ersatzfunktion erzeugt.')
    archive.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='qt5_stage723_', dir=archive.parent) as temp:
        out = Path(temp)
        objects = []
        for name in MODULES:
            obj = out / (name + '.o')
            flags = ('-fno-ipa-icf',) if name == 'jitObject' else ()
            print(f'Stage 723: C++ {runtime / (name + ".cc")}', flush=True)
            run([compiler, *flags, *CXX_FLAGS, '-c', runtime / (name + '.cc'), '-o', obj], runtime)
            if name == 'jitObject':
                verify(obj, nm)
                print('Stage 723: jitObject.o: Native VMT-Symbole OK.', flush=True)
            objects.append(obj)
        for name, output, flags in ASM_MODULES:
            obj = out / output
            print(f'Stage 723: NASM {name}', flush=True)
            run([nasm, *flags, '-f', 'win32', '-o', obj, name], runtime)
            objects.append(obj)
        result = out / archive.name
        run([ar, 'rcs', result, *objects], runtime)
        verify(result, nm)
        os.replace(result, archive)
    print(f'Stage 723: Neues Runtime-Archiv: {archive}', flush=True)
