# Stage 713 — O3 native code and COFF size

Baseline: d64_dism_stage712.zip. Only the O3 size pipeline is extended. O0/O1/O2 are unchanged. The new pass runs after the O3 TObject optimization and before the GUI externalizes import declarations or converts the assembly to AT&T syntax.

## Implementation

- Iteratively eliminate unreferenced private `__dbase_raise_*` helpers and known native string/exception helpers with a recognized terminal RET. An explicit reference to any internal label, public declaration, VMT or other data reference protects the whole routine. The pass also checks against fallthrough into a candidate.
- Remove unused compiler-generated numeric byte-string blocks for private throw class names and `__dbase_text_N` constants. Remove unreferenced fixed runtime import declarations only from a whitelist. Preserve user FFI imports outside that whitelist, public class factories, VMTs, ABI guard and packed BSS state.
- Remove old O1 instruction placeholder comments, using `%line` for retained logical locations without inserting empty placeholder rows. Refuse unresolved preprocessor includes/macros (the normal compiler pipeline invokes this before sidecar externalization).
- No DLL rebuild or ABI change. Active exception routines are not merged; live routines and their state are kept. No general linker garbage collection or whole-program optimizer is claimed.

## Original supplied PE32 example

The original and optimized ASM and include are stored in `examples/dbase/stage713/before` and `after`. The actual internal Stage 712 assembler/COFF writer/PE linker was used; the Programme object was namespaced and linked with the same small O0 entry module `? "OK"` in both measurements. COFF metadata compression was disabled in both builds. The attachment itself has no `_start`, so the EXE figures are for that controlled comparison, not the user's full project.

| Metric | Before | After |
|---|---:|---:|
| ASM bytes | 30960 | 20884 |
| Import sidecar bytes | 5251 | 1238 |
| Native text bytes | 3180 | 1928 |
| Initialized data bytes | 423 | 323 |
| BSS bytes | 136 | 136 |
| Relocations | 340 | 194 |
| Defined symbols | 161 | 128 |
| Imports | 75 | 18 |
| COFF bytes | 28710 | 16361 |
| Linked EXE bytes | 7168 | 5632 |

## Verification

`python -m pytest -q test_stage713.py test_stage700.py test_stage704.py` — 39 passed (9 new tests, 30 prior tests). Tests include real PE32/PE64 assembly and linking, the original attachment, multiple referenced exception helpers, protected labels, logical source positions, O3 idempotence, and execution of linked PE64 images with mocked Windows/Qt5 imports. Constructor output is identical at O0 and O3. A separate larger regression run timed out after 47 passing indicators; no final result was produced. Native Windows execution and a complete regression run remain unverified. Actual final EXE size depends on link inputs and PE file/section alignment.
