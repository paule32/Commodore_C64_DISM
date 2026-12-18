#!/usr/bin/env python3
"""Stage 723: build and check the exact archive used by qmake, without bash."""
from pathlib import Path
import argparse
import os
import re
import shutil
import subprocess
import sys

if __package__:
    from . import build_native_runtime
else:
    import build_native_runtime

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ('_d64_native_vmt_inherit_abi', '_jit_default_tobject_vmt_abi',
            '_jit_get_virtual_vmt')
OBSOLETE = '_jit_vmt_inherit_abi'


def tool(name, compiler=None):
    if compiler:
        candidate = Path(compiler).parent / (name + ('.exe' if os.name == 'nt' else ''))
        if candidate.is_file():
            return str(candidate)
    found = shutil.which(name)
    if not found:
        raise RuntimeError(f'{name} fehlt im PATH.')
    return found


def check_archive(archive, nm):
    if not archive.is_file():
        raise RuntimeError(f'Runtime-Archiv fehlt: {archive}')
    result = subprocess.run([nm, '-g', '--defined-only', str(archive)],
                            check=True, capture_output=True, text=True, errors='replace')
    names = set(re.findall(r'^\s*[0-9a-fA-F]+\s+T\s+(\S+)\s*$', result.stdout, re.M))
    missing = set(REQUIRED) - names
    if missing or OBSOLETE in names:
        related = sorted(n for n in names if 'vmt' in n.casefold())
        print('Stage 723: Gefundene VMT-Symbole: ' + ', '.join(related), flush=True)
        details = []
        if missing:
            details.append('fehlend: ' + ', '.join(sorted(missing)))
        if OBSOLETE in names:
            details.append('alter Export: ' + OBSOLETE)
        raise RuntimeError(f'Inkompatibles Runtime-Archiv {archive}: ' + '; '.join(details))


def prepare(root, mode, compiler, nm, *, builder=None):
    runtime = root / 'runtime'
    archive = runtime / 'win32/libd64_qt5_native.a'
    print(f'Stage 723: Archiv: {archive}', flush=True)
    if mode != 'rebuild':
        try:
            check_archive(archive, nm)
        except (RuntimeError, subprocess.CalledProcessError) as error:
            if mode == 'check':
                raise
            print(f'Stage 723: {error}; Neuaufbau.', flush=True)
        else:
            print('Stage 723: Native VMT-Symbole OK.', flush=True)
            return
    archive.unlink(missing_ok=True)
    try:
        if builder is None:
            ar = tool('ar', compiler)
            nasm = tool('nasm', compiler)
            print(f'Stage 723: Direkter Build: g++={compiler}; nm={nm}; ar={ar}; nasm={nasm}', flush=True)
            build_native_runtime.build(runtime, archive, compiler, nm, ar, nasm, check_archive)
        else:
            builder(runtime, archive, compiler, nm)
        check_archive(archive, nm)
    except (OSError, RuntimeError, subprocess.CalledProcessError):
        archive.unlink(missing_ok=True)
        raise
    print('Stage 723: Native VMT-Symbole OK.', flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    for mode in ('rebuild', 'ensure', 'check'):
        modes.add_argument('--' + mode, dest='mode', action='store_const', const=mode)
    args = parser.parse_args(argv)
    try:
        compiler = tool('g++')
        nm = tool('nm', compiler)
        prepare(ROOT, args.mode, compiler, nm)
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f'FEHLER Stage 723: {error}', file=sys.stderr, flush=True)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
