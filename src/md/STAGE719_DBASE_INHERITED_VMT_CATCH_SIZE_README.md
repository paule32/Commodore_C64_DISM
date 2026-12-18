# Stage 719 - inherited VMT slots and compact CATCH dispatch

Basis: d64_dism_stage718.zip. The exact uploaded App001.generated.pe32(2).asm and
App001.generated.pe32.extern(1).inc are retained byte-for-byte in
examples/dbase/stage719/before. The filenames there match the source's original
%include directive. The after directory applies only the new Stage 719 pass to
the expanded attachment (not the entire older O3 pipeline a second time).

## O3 changes

* The three tables in the attachment differ in their destructor pointers.
  The remaining eight virtual methods are inherited. A compact VMT with bits
  31 and 30 set in instance_size stores the precise destructor directly in
  the existing final header word. Ordinary virtual calls resolve the method
  through parent VMTs, using the original object as Self. The ABI does not
  change the six-word header size. Identical complete tables are still pooled
  by Stage 670; actual ordinary method overrides keep their full tables. A
  table with references that cannot all be replaced is kept. TObject's
  default nine-entry table is still provided by the Stage 679 DLL runtime.
* Known, default TObject source-method wrappers are removed only if all body
  labels are unreferenced after table removal, including data, calls and
  export declarations; their now-unused known DLL imports are removed too.
* CATCH uses exact sets of valid project Exception IDs. Consecutive sets of
  at least three IDs become unsigned closed-range comparisons. Sparse sets
  are split into consecutive ranges and single comparisons; IDs in gaps,
  zero and invalid negative/large unsigned IDs do not match. Small sets
  retain comparisons where the range would not save code. CATCH order,
  exception context, class IDs, FINALLY, and rethrow are unchanged. Jumps to
  immediately following generated labels (including across %line) disappear.
  The optimizer retains logical line mappings and does not add blank fillers.
* The new pass is enabled only in O3. PE32 and PE64 are supported by the code
  generator. O0/O1/O2 do not use the inherited VMT format.

## Runtime rebuild REQUIRED

New explicit DLL export jit_vmt_inherit_abi @2086, without renumbering old
exports. A loader guard import is generated for the new VMT format; the
Stage-679 guard stub is reused when possible. Runtime deployment now requires
that export. Build d64qt5/build_d64qt5_mingw32.bat with the existing supported
MinGW32/Qt5 toolchain, then rebuild/assemble/link all project modules. Both
runtime/jitObject.{cc,h} and runtime/compiler/jitObject.{cc,h} are updated.
Old normal legacy/shared/null-table VMTs remain supported. The compiler
reserves bit 30 as well as bit 31, limiting a generated instance size to
less than 1 GiB. Old external shared-table VMTs with an instance size >=1 GiB
would be ambiguous with this format; normal previously emitted VMTs are
compatible. Lookup follows parent links, so the new representation trades a
small lookup cost for reduced storage; malformed/cyclic parent chains are
rejected, including a defensive limit of 4096 inherited hops. No new thread
support or cross-COFF class identity unification is implied.

## Measured exact attachment (real internal PE32 assembler/COFF writer/linker)

| Item | Before | After |
| --- | ---: | ---: |
| ASM bytes | 50177 | 45279 |
| EXTERN bytes | 2911 | 2337 |
| Machine code | 4986 | 4515 |
| Initialized data | 732 | 624 |
| COFF bytes | 31210 | 27814 |
| EXE bytes | 7680 | 7168 |
| Relocations | 588 | 521 |
| Symbols | 289 | 268 |
| Imports | 42 | 35 |

The 108 bytes of initialized data saved are all three nine-pointer tables.
The header destructor field retains each class's own function address.
The DLL's one shared default table is not replicated in the EXE.
For the exact attachment, the 15 comparisons and 15 branches become two
comparisons and two branches; the jump directly to dispatch is removed.
EXE raw size also depends on section alignment and project link inputs.

## Tests

23 new Stage-719 tests plus the Stage-715 deployment test: 24 passed (final
focused pytest invocation). New tests include exact attachment assembly and
link, PE32/PE64 compiler output and two COFF modules, actual PE64 O0/O3
execution using the existing mocked Windows/Qt5 imports, exhaustive sparse
and contiguous dispatch tests (including gaps, zero and out-of-range values),
logical source positions, virtual overrides, external table references,
repeatability and the real C++20 jitObject implementation compiled on Linux.
Stage 705/706/718 mock fixtures were adapted to the new VMT/branch format
without changing their expected runtime results. A combined 73-test run
reached 100% with no reported failures, but was interrupted before the final
pytest summary. Three older Stage-679 failures were reproduced in unmodified
Stage 718: two O2/O3 output-count assertions and a missing project-config
fixture key. The larger historical suite was interrupted.

The full native Windows Qt5 DLL has NOT been built or executed here. The exact
PE32 attachment has been assembled and linked, not executed on Windows.
No DLL binary is provided. Stage 718's shared exception state is unchanged.
