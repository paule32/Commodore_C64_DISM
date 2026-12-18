# Stage 720 - jit_vmt_inherit_abi link and build fix

Binding base: user-uploaded d64_dism_stage719(1).zip (1691 entries).
The user's explicit DEF ordinals are preserved byte-for-byte, including
jit_vmt_inherit_abi @70 and jit_default_tobject_vmt_abi @71.

## Findings and correction

The new ABI probe is already implemented in both jitObject.cc copies and
listed in d64qt5_bridge.def. It must not be replaced by a dummy in the EXE:
Stage 719's compact inherited VMT format requires the matching runtime.
The original internal PE32/PE64 linker's default import map lacked this
name and its generated alias. A bare external reference reproducibly failed
in the original PE32 linker. Register both capability probes and their
compiler aliases in the shared default import map; explicit imports still
have priority. The probes remain name imports even when ordinary ordinal
conversion is enabled, so a renumbered old DLL cannot falsely satisfy them.

The archive also contains historical qmake Makefiles which do not include
the embedded native archive. Both supported build scripts now explicitly
rebuild the native archive before the Qt DLL link, regenerate the Makefiles,
and check the actual resulting PE32 export table with verify_runtime_exports.py.
The existing runtime/build.qt5_embedded.win32.sh already verifies the actual
COFF symbols in jitObject.o using nm. The DEF is an additional qmake native
archive dependency. The user's commented-out batch ABI generator is retained.
The script does not renumber exports or change the VMT implementation.
Runtime deployment now lists incompatible DLL paths and missing export names.

## Build

Use the MSYS2 MINGW32/Qt5 environment (bash, g++, nasm, ar, nm, qmake,
mingw32-make, python available). From d64qt5 run build_d64qt5_mingw32.bat
or bash build.sh. The canonical output is release/libd64_qt5.dll.
The verifier may also be run manually with:
    python verify_runtime_exports.py release/libd64_qt5.dll
No full Windows Qt5 DLL is built or distributed in this environment.
Rebuild the DLL and recompile/assemble/link all project modules, using O3
if desired. This does not disable Stage 719's optimizations.

## Evidence

Original uploaded Stage 719: test_plain_external_probe[jit_vmt_inherit_abi-32]
reproduces "COFF32-Linker: externe Symbole nicht aufgeloest: jit_vmt_inherit_abi".
Patched Stage 720: pytest -q test_stage719.py test_stage720.py --maxfail=1:
35 passed, including 12 new tests. The new tests link PE32 and PE64 objects
with undecorated/decorated/aliased EXTERN probes; verify actual PE import
names and simulated PE DLL export tables; reject missing exports; check
build ordering and preserve the user's ordinal. The actual jitObject.cc was
also compiled to Windows i686 COFF with Clang and nm confirmed defined
T _jit_vmt_inherit_abi and T _jit_default_tobject_vmt_abi. This is not a
complete MinGW/Qt5 DLL build or a native Windows execution test.
