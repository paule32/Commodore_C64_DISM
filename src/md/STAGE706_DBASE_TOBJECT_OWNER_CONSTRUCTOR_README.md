# Stage 706: TObject owner constructor

Baseline: d64_dism_stage705.zip. A custom root class may now declare
`PROCEDURE __ini__(AOwner)` and a non-owning pointer property `PUBLIC Parent = NULL`
(or `PUBLIC Parent`), then assign `Parent = AOwner`. Use `NEW TObject(owner)`
with a previously created native object or `NEW TObject(NULL)`; omitting the
owner defaults to NULL. `super().__ini__(AOwner)` forwards an owner pointer;
`super().__ini__()` supplies NULL when the inherited constructor takes an owner.
The nearest inherited constructor is resolved across intermediate classes.

The runtime VMT initialization callback remains a Self-only function; field
initialization and the source constructor are separated, and pointer properties
are included in the inherited instance layout. Owner references are not owned
allocations and are not automatically freed. ANSI string constructors retain
the existing ABI; a derived one-parameter constructor which directly forwards
its parameter to an owner constructor is inferred to accept an owner pointer.
A synthetic exception whose inherited constructor takes an owner receives NULL;
its Message is assigned via the existing setter.

Scope: one constructor parameter, native object alias or NULL, direct SUPER
forwarding, no arbitrary pointer arithmetic, no direct PRG-level owner field
read/write or direct constructor method call. The supplied default System.Objects
source is unchanged (users can add the new declaration). A numeric field
initialized to 0 is not a pointer field: declare Parent with NULL instead.
Other TObject standard methods retain their existing low-level emitter.
No runtime DLL ABI change. No Windows/PyQt5 native execution performed.

Tests: 18 Stage-706 tests, including PE32/PE64 O0/O3 COFF+PE link,
modified stock System.Objects, inherited/forwarded owner, synthetic exceptions,
invalid arguments, and two linked PE64 executions on Linux using mock Windows
imports. 65 prior Stage-602/701/705 tests (plus 4 subtests) passed before the
final narrow native-owner validation adjustment. Python syntax and ZIP checked.
