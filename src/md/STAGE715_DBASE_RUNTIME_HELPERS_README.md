# Stage 715 - dBASE O3: shared helper bodies in libd64_qt5.dll

Base: d64_dism_stage714.zip. The two Stage-714 local helper bodies are now
replaced, for exact supported templates, by C-ABI calls into libd64_qt5.dll.
No external helper DLL is introduced. Existing ordinals and core ABI hash are
unchanged. O0/O1/O2 compiler generation is unchanged.

## New exports

* DBaseQtWriteIndirect @1033: (address of text pointer, address of length,
  address of the module's output-state binding). Selects DEBUG/CONSOLE using
  the same rule as Stage 714. Reads pointer and length **after** the visibility
  callback; uses the explicit module state rather than a process-global state.
* DBaseQtMakeException @1034: pointer to a 13-pointer descriptor (52 bytes on
  PE32, 104 bytes on PE64). Five caller-owned state addresses and eight
  callback pointers/slots: malloc, free, memcpy, lstrlenA, create0,
  createOwner, setMessage, getMessage. Exactly one create slot is nonzero.
  Preserves the allocation/copy/constructor/setter/getter/list-registration/
  temporary-release sequence, including allocation-failure behavior.
  All allocations are made and freed through the original caller's callbacks,
  and the linked instance factory and VMT remain in the original module.
  The descriptor is borrowed only during a call. No DLL-global exception
  state or CRT heap transfer. Win32 lstrlenA callback remains stdcall;
  all other callbacks and exports are cdecl (PE64: Windows x64 ABI).

The optimizer matches the full Stage-714-generated helper templates and rejects
foreign references to helper internals or unsupported constructor forms.
Zero-argument and null-owner factory variants are supported. Other patterns,
including explicit message/tagged/code constructors, retain the Stage-714
local implementation. The Stage-714 thresholds (at least three dynamic
outputs, at least two matching exception materializations) still apply.
EXTERN imports are emitted by name; the two short names avoid an additional
512-byte .idata alignment block in the supplied example. State descriptors
are relocatable and isolated by the existing Programme COFF namespace logic.
The existing O2 output descriptor is reused if it matches exactly.

## Rebuild REQUIRED

Run `d64qt5\build_d64qt5_mingw32.bat` from the extracted source tree using
Qt5/MinGW32 and the existing runtime build prerequisites. The deployment
check now requires both new exports, even when deploying for older compiler
optimization levels; existing binaries remain compatible with the new DLL.
Install the resulting `d64qt5/release/libd64_qt5.dll` and rebuild dBASE Module
and Programme COFF files with O3. A Stage-714 DLL cannot run a Stage-715
binary importing the new routines. No compiled Qt DLL is included here.
The existing Qt5 embedded-runtime project supports MinGW32 only; the compiler
PE64 code and ABI are tested with the Linux Microsoft-x64 ABI test harness,
not with a Windows PE64 Qt runtime build. The full Windows Qt5 build and
native GUI execution have not been performed in this environment.

## Actual attached App001 PE32 measurement

The before ASM is the user's `App001.generated.pe32(1).asm`, with the
matching Stage-714 EXTERN sidecar recovered from the project archive. The
comparison uses the real internal assembler, COFF writer and PE linker with
the same settings, without extra packing. Figures are bytes unless noted.

| Metric | Before | After |
|---|---:|---:|
| ASM | 48264 | 45660 |
| EXTERN include | 2837 | 2911 |
| ASM physical lines | 1848 | 1777 |
| Assembled code | 4778 | 4398 |
| Initialized data | 668 | 720 |
| BSS | 361 | 361 |
| COFF | 30467 | 29484 |
| EXE | 7680 | 7168 |
| PE .text virtual size (includes data/thunks) | 5762 | 5438 |
| PE .text raw size | 6144 | 5632 |
| PE .idata virtual size | 989 | 1019 |
| PE .idata raw size | 1024 | 1024 |
| Relocations | 545 | 517 |
| Symbols | 290 | 281 |

New DLL exports add two import names, remove the no-longer-used direct
DBaseQtAppendDebug import, and add descriptor data; the resulting total
EXE is 512 bytes smaller. Gains in other EXEs depend on section alignment.
The DLL's own size increase has not been measured. Example files are in
examples/dbase/stage715/{before,after}.

## Tests

11 new Stage-715 tests, 119 prior regression tests passed (1 known XFAIL),
3 targeted old export/deployment tests passed. The new tests cover actual
attachment sizes, both PE architectures, factory signatures, PE64 execution,
callback timing, OOM/factory failures, separate COFF units, line maps and
runtime deployment. The C++20 implementation was compiled and executed
with native test sinks and also compiled into the PE64 mock runtime.
The historical O2 test test_o2_uploaded_app001_links_with_sidecar fails on
both Stage 714 and Stage 715 because the current attachment is already O2/O3
optimized. Another broader historical test run was interrupted before its
final report (two test failures displayed); not a complete pass.
