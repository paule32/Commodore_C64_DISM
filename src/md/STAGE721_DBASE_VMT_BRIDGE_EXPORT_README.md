# Stage 721 - Qt5 DLL link: jit_vmt_inherit_abi

Base: d64_dism_stage720.zip. The reported failure is in MinGW32 GCC 16.1
ld during the DLL build, not in the internal dBASE COFF linker. The build
log already lists the native archive with --whole-archive. The precise
cause of the missing export in that particular installation is not proven.

For the embedded Qt5 runtime only, the native implementation now defines
`d64_native_vmt_inherit_abi` (ordinary C cdecl symbol, not a DLL export).
The Qt bridge defines the public `jit_vmt_inherit_abi` export and calls
that private native symbol. It cannot link against an old native archive.
The standalone native runtime keeps the original public probe. Both
jitObject source/header copies are synchronized. The Stage 719 VMT
layout and implementation are unchanged. The DEF and user ordinals @70
and @71 are unchanged, as are all existing generated-program imports.
The native archive build disables GCC IPA identical-code folding for
jitObject.cc only, as a precaution, and verifies both probe symbols in the
actual archive before linking, rejecting an old public-probe definition.
The Stage 720 final PE export validation remains in place.

## Build

Replace the modified sources in the existing project tree. In the MSYS2
MINGW32 shell:

    cd d64qt5
    ./build_d64qt5_mingw32.bat

The native build should print `Stage 721: VMT ABI im nativen Archiv geprueft.`
The batch script already forces an archive rebuild and a fresh bridge
object. Expected output: release/libd64_qt5.dll. Check with:

    python verify_runtime_exports.py release/libd64_qt5.dll
    objdump -p release/libd64_qt5.dll | grep jit_vmt_inherit_abi

If native or bridge objects from older stages remain in a local tree,
remove runtime/win32/qt5_embedded, runtime/win32/libd64_qt5_native.a and
 d64qt5/release/d64qt5_bridge.o (relative to project root) and rebuild.
The public ABI is unchanged; existing Stage 719/720 generated EXEs do not
need recompilation solely for this fix. Deploy the rebuilt matching DLL.

## Verification

38 tests passed (test_stage721.py, test_stage720.py, test_stage719.py).
Both actual jitObject.cc copies and the actual bridge export header were
compiled to i686 Windows COFF using Clang. A GNU ld i386pe DLL link with
--whole-archive and the unchanged probe ordinals succeeded for both.
The actual PE export table includes both public probes and excludes the
private symbol; a stale archive fails linking. Heap and printf dependencies
were stubbed only for this isolated link test. Full Windows/Qt5/MinGW32 GCC
16.1 build and execution are not available here. No DLL binary is shipped.
