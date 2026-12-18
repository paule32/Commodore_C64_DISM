# Stage 724 - qmake native Windows Python path fix

Baseline: d64_dism_stage723.zip. The user's MinGW32 log confirms the direct
build produced jitObject.o and libd64_qt5_native.a with all required VMT
symbols. The remaining failure is the QMAKE_PRE_LINK recipe: qmake emits
/T/GitHub/.../prepare_native_runtime.py and native Windows Python resolves
it as T:/T/GitHub/.../prepare_native_runtime.py.

Both qmake recipes now use the relative filename prepare_native_runtime.py
instead of converting $$PWD via shell_path/shell_quote. The supported build
is in-source, in d64qt5, as already required by the relative native archive
and prerequisites. The batch and shell entrypoints change to that directory.
The Python program derives the project root from __file__, not the working
directory. Pre-link archive verification remains active. No change to native
runtime, compiler, export ordinals or batch script. Shadow builds are not
added by this patch.

Overwrite d64qt5/d64qt5_bridge.pro and run build_d64qt5_mingw32.bat again.
The script already removes old qmake Makefiles and regenerates them. The
pre-link command should now read: python -u prepare_native_runtime.py --ensure

Tests: 19 passed (Stage 722/723/724), 15 passed (Stage 720/721), 34 total.
Four new cases: Windows path semantics, both recipe invocations using GNU make
in a directory with spaces, actual pre-link archive verification via Python
and GNU nm with a real i686 COFF VMT archive. qmake, Windows and Qt5 are not
installed here; the full Windows DLL build is not verified. No DLL binary.
