# Stage 722 - Native Qt5 runtime archive preflight

Baseline: d64_dism_stage721.zip. The reported MinGW32 error is an undefined
reference to d64_native_vmt_inherit_abi in d64qt5_bridge.o. The user log lacks
Stage 721's native archive verification message; the exact local build-script
version and archive contents are not available. No further symbol renaming or
fallback ABI stub is introduced.

- prepare_native_runtime.py resolves the repository from its own file path,
  prints the exact archive/build-script/tool paths, prefers the MSYS2 bash
  belonging to the selected g++ installation and independently checks the
  produced archive with nm. Required strong C symbols: the private inheritance
  probe, the default TObject probe and jit_get_virtual_vmt. The old public
  inheritance probe must not also be defined in the native archive.
- --rebuild removes the old archive before invoking the explicit script, then
  verifies the new archive. A failed or invalid build removes its output.
- --check is read-only. --ensure verifies first and rebuilds if incompatible.
- Both official Qt5 build launchers invoke --rebuild before qmake. The batch
  file regenerates the ABI include from the unchanged DEF table.
- qmake's native archive target uses --rebuild; QMAKE_PRE_LINK uses --ensure
  immediately before the DLL link even when the archive target was up to date.
  The existing in-source Qt5 build layout is retained.

Windows/MSYS2 usage from d64qt5:

    python -u prepare_native_runtime.py --rebuild
    python -u prepare_native_runtime.py --check
    ./build_d64qt5_mingw32.bat

After success, verify_runtime_exports.py checks the actual DLL exports as in
Stage 721. If the rebuild fails, inspect the printed paths and error; replace
both runtime/jitObject.cc and runtime/build.qt5_embedded.win32.sh with the
archive versions (and the d64qt5 build files). The private symbol must not be
exported by the DLL. The public export @70 and default probe @71 are unchanged.

Tests: 24 passed (Stage 722, 721, 720), 23 Stage 719 tests passed, 14 additional
Stage 678/680 tests passed (2 old ordinal-dependent tests excluded; one was
observed failing). The Stage 721 tests cross-compile actual runtime code and
link a minimal PE32 DLL. Stage 722 tests use real PE32 COFF archives, including
stale/missing/valid archives and fake script exit/no-output cases. Full Qt5 /
MSYS2 / GCC 16.1 build and actual qmake Makefile generation are not available
in this environment. No DLL binary included. No compiler or VMT ABI changes.
