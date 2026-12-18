# Stage 725: separate native dBASE project units (PE32 / PE64)

Base: d64_dism_stage724.zip. The selected Module is the final EXE or
CLASS DLL; Programme leaves are its separate PRG/COFF contributors.

## Why
Stage 724 expanded includes, emitted native class implementations in each
translation unit, then concatenated all assigned COFF input sections. Private
symbol namespaces prevented duplicate-symbol errors but did not remove code,
VMT or other data copies. Include guards did not span translation units.

## Build
Save all assigned PRG/include files, select the named EXE or DLL profile and
its start source, compile and assemble each assigned Programme and the Module
source, then Link on the Module. No change to source include syntax. The same
Stage 724 Qt5 DLL is sufficient (it must already support the Stage 719 ABI).
Do not link pre-725 objects into the new project: the ownership marker checks
all source/dependency hashes, source identity, target and compiler settings.
Change of a source/assignment requires recompilation of the contributors.

## Implementation
- Shared project declaration snapshot after the existing preprocessor, with
  physical include origin and one owner for each native class. A separately
  assigned include owns its implementation; an include-only source is emitted
  by its first consumer. Conflicting definitions/prototypes are rejected.
- Native methods, field accessors, allocation factories and VMTs in the owner
  only. Shared native string helpers and exception raise/cleanup logic in the
  main; Stage 718 exception state still allocated once in the EXE. Stage 719
  inherited VMT ABI retained. Project-wide pooling of identical method tables.
- EXE Programme code generation does not emit a second EXE entry/teardown or
  private copy of the main PRG state. The compatibility entry marker is removed
  by the existing Programme assembly path. FUNCTION/PROCEDURE specializations
  used by the main go into their owning source's COFF text section; their
  existing static parameter/result/literal storage is in the main. The analysis
  and specialization can be repeated during compilation; the emitted/linked
  implementations are not repeated. The existing main PRG include semantics
  still determine which ordinary routines are visible and instantiated.
- Shared COFF symbols keep their canonical names; private symbols stay local.
  The GUI link path verifies one current unit marker per assigned source and
  rejects stale/foreign or duplicate implementations before creating an image.
- Fixed a pre-existing numeric slot-copy issue: PE64 copies a full qword;
  PE32 copies the high word through a register-based address, avoiding the
  assembler's symbol+4 relocation limitation. Necessary for correct ordinary
  FUNCTION returns across unit boundaries.

## Limits
Named Windows dBASE EXE and existing native CLASS DLL projects only; no new
standalone DLL routine/exception ABI, no new FORM/TurboVision backend. Existing
standalone compilation is not partitioned. Programme top-level executable
statements are rejected instead of silently stripped with their entry point;
move these into a procedure/method or the Module entry. Include-only text and
macros still obey existing preprocessor semantics. No new automatic unit
initialization or general linker dead-code elimination. Some globally visible
class functions are intentionally retained for other units. Ordinary routine
specializations still use the existing static slots, not a new reentrant ABI.

## Tests
`pytest -q test_stage725.py`: native compiler, assembler, COFF writer and PE
linker for both architectures; O0/O3, CLASS DLLs, cross-unit method calls and
exception propagation, ordinary function/procedure calls, stale object checks,
include-only owner, compressed COFF metadata. PE64 execution uses Linux test
loader with Windows-ABI runtime mocks. Full Windows/Qt5 GUI runtime not tested.

Representative PE32 O3 four-source fixture (main, TObject, TBase, TChild),
old nonpartitioned path versus new partitioned path: combined assembly bytes
35425 -> 28428, combined COFF bytes 25092 -> 22561, EXE bytes 5632 -> 4608.
TObject VMT count 4 -> 1. This is a controlled fixture, not a measurement of
an actual user's final image.
