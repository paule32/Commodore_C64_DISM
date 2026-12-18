# Stage 723 - direct PE32 native runtime build

Baseline: d64_dism_stage722.zip. The reported log shows Stage 722's Python
preflight calling runtime/build.qt5_embedded.win32.sh, followed by that
script's success message, but not Stage 721's native ABI verification.
The script shipped in Stage 722 cannot normally reach that success message
without finding the private probe in both jitObject.o and the archive.
This indicates a locally different script/source/build, not a confirmed GCC
16.1 defect. The actual user's local source and archive are unavailable.

The official batch, shell and qmake paths already call prepare_native_runtime.py.
They now build the archive directly through Python subprocess argument lists,
using the selected MinGW32 g++, ar, nm and NASM, without an MSYS shell script.
The direct builder keeps the previous C++ and NASM flags, including
D64_QT5_EMBEDDED and -fno-ipa-icf for jitObject.cc. It compiles the absolute
jitObject.cc path first, prints source/header hashes and checks that the
Stage-719 VMT inheritance and Stage-721 probe are present. The object is
checked with nm before any other source is compiled. All 9 C++ and 5 NASM
objects are built in a fresh temporary directory. The archive is checked
before atomic publication, checked again by the caller, and removed on error.
No fake ABI probe or change to export ordinals is introduced. The old shell
script is retained for legacy manual use, not called by official Qt builds.

Use a fresh extraction of Stage 723, or explicitly overwrite the listed files
from stage723_runtime_fix.zip on a Stage-722 installation. Do not use an
update-only extraction that may retain locally newer files. The fix archive
also contains the unchanged Stage-722 VMT sources/header pairs to restore
potentially stale local copies. Back up local edits before replacing files.

From d64qt5 in MSYS2 MINGW32:

    python -u prepare_native_runtime.py --rebuild
    python -u prepare_native_runtime.py --check
    ./build_d64qt5_mingw32.bat

Expect Stage 723: Direkter Build, Stage 723: jitObject.o: Native VMT-Symbole OK.,
and Stage 723: Native VMT-Symbole OK. If a probe is still missing, the log now
shows the exact source SHA256 and all found VMT symbols, and fails before qmake.

Tests: 30 passed (6 new Stage 723, 24 Stage 720/721/722). The new direct-build
integration test compiles the actual jitObject.cc to i686 Windows COFF using
Clang and uses actual GNU ar/nm; unrelated C++ and NASM members are empty
COFF test objects. Prior Stage 721 tests link actual minimal PE32 DLLs using
GNU ld and inspect the exports. Full MinGW32 GCC 16.1, NASM, Qt5 and qmake are
not installed here; the full production DLL build has not been verified.
No DLL binary included. Compiler, runtime VMT code and ordinal map unchanged.
