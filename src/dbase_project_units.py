"""Stage 725: declaration/implementation ownership for a named PE image.

Includes keep their preprocessor semantics. Native class declarations are
collected with their physical source origins; each implementation has one
COFF owner. Standalone compilation does not enter this scope.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, replace, fields, is_dataclass
from hashlib import sha256
from pathlib import Path
import re

_CURRENT = ContextVar('dbase_project_units', default=None)
MARKER = '__dbase725_unit_'
_SHARED_PREFIXES = ('__dbase_cls_', '__dbase_vmt_', '__dbase725_table_',
                    '__dbase_raise_', '__dbase_native_throw_class_',
                    '__dbase_function_', '__dbase_procedure_')
_WORD = re.compile(r'\b[A-Za-z_][\w]*\b')


def path_key(path):
    return str(Path(path).resolve()).casefold()


def class_signature(c):
    # Line numbers differ after include expansion. String literals and method
    # bodies must NOT be case-folded: that would hide differing definitions.
    return (c.name.casefold(), c.parent.casefold(), c.custom,
            tuple((m.kind, m.name.casefold(), m.parameters, m.result_type,
                   tuple(s for _,s in m.body)) for m in c.methods),
            tuple((p.name.casefold(),p.visibility,p.initial_value) for p in c.properties))


@dataclass(frozen=True)
class ProjectUnits:
    paths: tuple
    classes: tuple
    owners: dict
    prototypes: tuple
    fingerprint: str
    target: str
    library: bool
    level: str
    needed: bool
    frontends: dict
    routine_owners: dict

    def owner(self, name):
        return self.owners.get(name.casefold(), self.paths[0])

    def unit_marker(self, filename):
        return MARKER + self.fingerprint + '_' + sha256(path_key(filename).encode()).hexdigest()[:16]


def _routine_signature(value):
    if is_dataclass(value):
        return (type(value).__name__, tuple((f.name, _routine_signature(getattr(value,f.name)))
                for f in fields(value) if f.name not in {'line','column','offset'}))
    if isinstance(value, (tuple,list)):
        return tuple(_routine_signature(v) for v in value)
    return value


def build_project_units(sources, *, target='pe32', include_paths=(), library=False, level='O0', config=()):
    from d64dbase.compiler import (preprocess_dbase_source, parse_dbase_statements,
        DBaseClassDefinition, DBaseRoutineDefinition)
    from d64dbase.object_abi import native_class_definitions
    from dbase_project_exceptions import build_project_registry
    sources = tuple((Path(p).resolve(), str(s)) for p,s in sources)
    paths = tuple(path_key(p) for p,_ in sources)
    if not paths or len(set(paths)) != len(paths):
        raise ValueError('Stage 725: doppelte Projekt-Quelldatei oder fehlendes Startmodul')
    definitions, origins, owners, prototypes = {}, {}, {}, {}
    frontends, routines, routine_origins, routine_owners = {}, {}, {}, {}
    own_classes, own_routines = set(), set()
    raw_files = {path_key(p):sha256(s.encode('utf-8')).hexdigest() for p,s in sources}
    for (filename, source), unit in zip(sources, paths):
        front = preprocess_dbase_source(source, filename=str(filename), target=target, include_paths=include_paths)
        frontends[unit] = front
        statements = parse_dbase_statements(front.preprocessed_source, filename=str(filename), target=target)
        for loc in front.source_locations:
            key = path_key(loc.filename)
            if key not in raw_files:
                raw_files[key] = sha256(Path(loc.filename).read_bytes()).hexdigest()
        for p in front.ffi_prototypes:
            k = p.name.casefold()
            normalized = replace(p, name=k, line=0)
            if k in prototypes and prototypes[k] != normalized:
                raise ValueError(f'Stage 725: widerspruechlicher DLL-Prototyp {p.name}')
            prototypes[k] = normalized
        for item in statements:
            if isinstance(item, DBaseRoutineDefinition):
                origin = path_key(front.source_locations[item.line-1].filename)
                key = item.name.casefold()
                if key in routines and (routine_origins[key] != origin or
                        _routine_signature(routines[key]) != _routine_signature(item)):
                    raise ValueError(f'Stage 725: Routine {item.name} mehrfach oder unterschiedlich definiert')
                routines.setdefault(key,item)
                routine_origins[key] = origin
                # Non-class routines retain the inclusion/specialization
                # semantics of the main PRG. Unassigned include files are
                # emitted in the main, not as surprise new COFF inputs.
                routine_owners[key] = origin if origin in paths else paths[0]
                if origin == unit:
                    own_routines.add((unit,key))
                continue
            if not isinstance(item, DBaseClassDefinition):
                # A Programme has no entry point. Its old top-level code was
                # silently stripped. Reject rather than discard or execute it twice.
                if unit != paths[0] and not isinstance(item, DBaseRoutineDefinition):
                    raise ValueError(f'Stage 725: ausfuehrbarer Top-Level-Code in Programme {filename.name}; '
                                     'bitte in eine CLASS-Methode oder das Startmodul verschieben.')
                continue
            origin = path_key(front.source_locations[item.line-1].filename)
            key = item.name.casefold()
            if key in definitions and (origins[key] != origin or
                    class_signature(definitions[key]) != class_signature(item)):
                raise ValueError(f'Stage 725: Klasse {item.name} mehrfach oder unterschiedlich definiert')
            definitions.setdefault(key,item)
            origins[key] = origin
            owners.setdefault(key, origin if origin in paths else unit)
            if origin == unit:
                own_classes.add((unit,key))
    for key,origin in origins.items():
        if origin in paths and (origin,key) not in own_classes:
            raise ValueError(f'Stage 725: Klasse {key} fehlt bei eigenstaendiger Uebersetzung von {origin}')
    for key,origin in routine_origins.items():
        if origin in paths and (origin,key) not in own_routines:
            raise ValueError(f'Stage 725: Routine {key} fehlt bei eigenstaendiger Uebersetzung von {origin}')
    native = native_class_definitions(tuple(definitions.values()))
    native_keys = {c.name.casefold() for c in native}
    # Include-only files have a deterministic first consumer, assigned files
    # own their own declarations. Builtin synthetic classes belong to root.
    owners = {k:v for k,v in owners.items() if k in native_keys}
    # All modules must agree on layout, including the compiler's synthetic
    # Exception family and the default TObject.
    registry = build_project_registry(sources, target=target, include_paths=include_paths)
    if registry.needed and not library:
        from d64dbase.object_abi import NativeClassProperty
        defaults = (
            DBaseClassDefinition('Exception','TObject',False,0,0,properties=(
                NativeClassProperty('Message','public','"Error."'),
                NativeClassProperty('Code','public','0'))),
            DBaseClassDefinition('DbException','Exception',False,0,0),
            DBaseClassDefinition('Win32Exception','Exception',False,0,0),
            DBaseClassDefinition('Win32FileException','Win32Exception',False,0,0))
        native += tuple(c for c in defaults if c.name.casefold() not in native_keys)
    fingerprint = sha256(repr((paths, sorted(raw_files.items()),
        sorted((k, class_signature(c), owners.get(k)) for k,c in definitions.items()),
        tuple(sorted(prototypes.items())), tuple(sorted(routine_owners.items())),
        # Cross-unit routine slots are numbered by the main analysis, so use
        # precisely the same expanded source snapshot for every contributor.
        (sha256(frontends[paths[0]].preprocessed_source.encode()).hexdigest()
         if any(v != paths[0] for v in routine_owners.values()) else ''),
        target, library, level, config)).encode()).hexdigest()[:24]
    return ProjectUnits(paths,native,owners,tuple(prototypes.values()),fingerprint,target,library,level,registry.needed,frontends,routine_owners)


@contextmanager
def project_unit_scope(plan, filename):
    if path_key(filename) not in plan.paths:
        raise ValueError('Stage 725: Quelle nicht im aktuellen Modul')
    token = _CURRENT.set((plan,path_key(filename)))
    try:
        yield
    finally:
        _CURRENT.reset(token)


def current_project_units():
    return _CURRENT.get()


def project_frontend(source, filename, target):
    scope = _CURRENT.get()
    if scope is None:
        return None
    plan,unit = scope
    front = plan.frontends.get(path_key(filename))
    if front is None or front.source != source or front.target != target:
        raise ValueError('Stage 725: Quelldatei/Target hat sich seit der Projektanalyse geaendert')
    return front


def foreign_routine_owner(name):
    scope = _CURRENT.get()
    if scope is None:
        return None
    plan,_ = scope
    owner = plan.routine_owners.get(name.casefold(), plan.paths[0])
    return owner if owner != plan.paths[0] else None


def owns_class(name):
    scope = _CURRENT.get()
    return scope is None or scope[0].owner(name) == scope[1]


def owns_shared_helpers():
    scope = _CURRENT.get()
    return scope is None or scope[0].paths[0] == scope[1]


def merge_project_declarations(statements, frontend):
    """Keep local source positions; other classes are metadata only."""
    scope = _CURRENT.get()
    if scope is None:
        return statements,frontend
    from d64dbase.compiler import DBaseClassDefinition
    plan,_ = scope
    local = {c.name.casefold():c for c in statements if isinstance(c,DBaseClassDefinition)}
    merged = tuple(local.get(c.name.casefold(),c) for c in plan.classes)
    keys = {c.name.casefold() for c in merged}
    return (tuple(s for s in statements if not isinstance(s,DBaseClassDefinition) or s.name.casefold() not in keys)+merged,
            replace(frontend, ffi_prototypes=plan.prototypes))


def shared_symbol(name):
    return str(name).casefold().startswith(_SHARED_PREFIXES)


def finish_unit_assembly(assembly, filename):
    """Publish cross-unit symbols before size optimization (keeps live bodies)."""
    scope = _CURRENT.get()
    if scope is None:
        return assembly
    plan,_ = scope
    if len(plan.paths) == 1:
        return assembly+'\nsection .text\n'+plan.unit_marker(filename)+':\n'
    code = '\n'.join(r.split(';',1)[0] for r in assembly.splitlines())
    defs = set(re.findall(r'(?m)^\s*([A-Za-z_]\w*):\s*$',code))
    imports = set(re.findall(r'(?mi)^\s*import\s+([A-Za-z_]\w*)\s*,',code))
    declared = set()
    for row in re.findall(r'(?mi)^\s*global\s+([^\n]+)',code):
        declared.update(x.strip() for x in row.split(','))
    # Internal branch labels are also kept in their unique class namespace.
    # They are not PE DLL exports (only explicit export directives are).
    public = sorted(x for x in defs-declared if shared_symbol(x))
    existing_externs = set()
    for row in re.findall(r'(?mi)^\s*extern\s+([^\n]+)',code):
        existing_externs.update(x.strip() for x in row.split(','))
    refs = sorted(x for x in set(_WORD.findall(code))-defs-imports-existing_externs if shared_symbol(x))
    head = (('global '+','.join(public)+'\n') if public else '')
    head += (('extern '+','.join(refs)+'\n') if refs else '')
    return head+assembly+'\nsection .text\n'+plan.unit_marker(filename)+':\n'


def validate_project_units(objects, plan):
    if len(objects) != len(plan.paths):
        raise ValueError('Stage 725: unvollstaendige Objektliste')
    # paths are case-folded; on POSIX this may differ from original case but
    # path_key is already normalized, so marker uses the same canonical text.
    expected = [MARKER+plan.fingerprint+'_'+sha256(p.encode()).hexdigest()[:16] for p in plan.paths]
    seen, definitions = set(), set()
    for obj,wanted in zip(objects,expected):
        markers = [m.group(0) for name,v in obj.symbols.items() if v is not None
                   and (m:=re.search(MARKER+r'[0-9a-f]{24}_[0-9a-f]{16}$',name))]
        if len(markers)!=1 or markers[0] != wanted or markers[0] in seen:
            raise ValueError('Stage 725: veraltetes/fremdes Objekt; alle Modul- und Programme-Dateien neu kompilieren und assemblieren')
        seen.add(markers[0])
        for name,v in obj.symbols.items():
            if v is not None and shared_symbol(name):
                if name in definitions:
                    raise ValueError(f'Stage 725: Implementierung doppelt: {name}')
                definitions.add(name)
    if seen != set(expected):
        raise ValueError('Stage 725: Objektliste passt nicht zum Modul')


def _definitions(text):
    return set(re.findall(r'(?m)^\s*([A-Za-z_]\w*):\s*$',text))


def _words(text):
    return set(_WORD.findall('\n'.join(r.split(';',1)[0] for r in text.splitlines())))


def partition_project_routines(assembly):
    """Move specialized text bodies to their source owner, retaining the
    existing static parameter/result/literal slots in the EXE owner.
    All codegen is performed from the identical main analysis snapshot.
    """
    scope = _CURRENT.get()
    if scope is None:
        return assembly, {}
    plan,_ = scope
    chunks = {}
    def move(match):
        name, body = match.groups()
        unit = plan.routine_owners[name.casefold()]
        if unit == plan.paths[0]:
            raise ValueError('Stage 725: unerwartete Routine-Zuordnung')
        chunks.setdefault(unit,[]).append(body)
        return ''
    root = re.sub(r'(?ms)^; __dbase725_routine_begin__ (\w+)\n(.*?)^; __dbase725_routine_end__\n', move, assembly)
    if '__dbase725_routine_begin__' in root or '__dbase725_routine_end__' in root:
        raise ValueError('Stage 725: unvollstaendige Routine-Markierung')
    if not chunks:
        return root, {}
    chunks = {p:'\n'.join(parts) for p,parts in chunks.items()}
    root_defs = _definitions(root)
    member_defs = {p:_definitions(text) for p,text in chunks.items()}
    all_defs = root_defs.union(*member_defs.values())
    from dbase_project_exceptions import NAMES
    state = set(NAMES)
    refs = {p:(_words(text)-member_defs[p]) & all_defs for p,text in chunks.items()}
    root_public = set().union(*refs.values()) & root_defs - state
    root_external = (_words(root) - root_defs) & all_defs
    if any(not shared_symbol(s) for s in root_external):
        raise ValueError('Stage 725: fremder interner Routinen-Sprung')
    for unit, names in refs.items():
        if any(not shared_symbol(s) for s in names-root_defs):
            raise ValueError('Stage 725: fremder interner Routinen-Sprung')
    def declarations(kind, names):
        return kind+' '+','.join(sorted(names))+'\n' if names else ''
    root = declarations('global',root_public) + declarations('extern',root_external) + root
    return root, {p:(declarations('extern',refs[p]-state), text) for p,text in chunks.items()}


def compile_project_member(source, *, filename, target, include_paths=(), peephole_options=None,
                           windows_application_mode='GUI',workstation_mode=False,debug_theme='default'):
    """Programme backend: native methods and owned specialized routine text.
    No independent executable startup or PRG-global storage is generated.
    """
    from d64dbase.compiler import (preprocess_dbase_source,parse_dbase_statements,
        DBaseCompileResult, DBaseCompilerError, remap_dbase_source_error, DBaseRoutineDefinition)
    from d64dbase.object_abi import emit_classes
    from windows_peephole import normalize_peephole_options
    front = project_frontend(source, filename, target)
    statements = parse_dbase_statements(front.preprocessed_source,filename=filename,target=target)
    statements, front = merge_project_declarations(statements,front)
    from d64dbase.compiler import DBaseClassDefinition
    classes = tuple(c for c in statements if isinstance(c,DBaseClassDefinition))
    try:
        imports, text, data = emit_classes(classes,target=target,ffi_prototypes=front.ffi_prototypes,
            filename=filename,optimize_null_comparisons=all(normalize_peephole_options(peephole_options).values()))
    except DBaseCompilerError as exc:
        raise remap_dbase_source_error(exc,front.source_locations) from None
    # Only declarations actually referenced by the member are needed. FFI
    # names keep their common link aliases; the linker emits one IAT thunk.
    imports += [p.import_line for p in front.ffi_prototypes]
    imports += ['import __dbase_ffi_lstrlenA, "kernel32.dll", "lstrlenA"',
                'import __dbase_exc_strlenA, "kernel32.dll", "lstrlenA"',
                'import DBaseQtAppendDebug, "libd64_qt5.dll", "DBaseQtAppendDebug"',
                'import DBaseQtFillBackground, "libd64_qt5.dll", "DBaseQtFillBackground"']
    plan,unit = _CURRENT.get()
    routine_externals = ''
    if unit in plan.routine_owners.values():
        from d64dbase.compiler import _stage12_compile_dbase_to_assembly
        from dbase_project_exceptions import current_project_exceptions, project_exception_scope
        from contextlib import nullcontext
        main = plan.frontends[plan.paths[0]]
        exc = current_project_exceptions()
        with project_unit_scope(plan,main.filename), (project_exception_scope(exc[0],owner=True) if exc else nullcontext()):
            raw = _stage12_compile_dbase_to_assembly(main.source,filename=main.filename,target=target,
                include_paths=include_paths,windows_application_mode=windows_application_mode,
                workstation_mode=workstation_mode,debug_theme=debug_theme).assembly
            _, chunks = partition_project_routines(raw)
        routine_externals, routine_text = chunks.get(unit, ('',''))
        text += routine_text.splitlines()
        imports += re.findall(r'(?mi)^import [^\n]+',raw)
    refs = _words('\n'.join(text+data))
    imports = [row for row in dict.fromkeys(imports) if row.split()[1].rstrip(',') in refs]
    # Empty compatibility markers are stripped by the existing GUI path.
    # No actual startup/teardown code or private EXE state is generated.
    assembly = '\n'.join([f'bits {64 if target=="pe64" else 32}', *imports,
        '; __d64_dbase_startup_begin__', 'global _start', 'entry _start',
        'section .text', '_start:', '    ret', '; __d64_dbase_startup_end__',
        *text, 'section .data', *data, 'section .bss', ''])
    return DBaseCompileResult(assembly=routine_externals+assembly,target=target,windows_application_mode='GUI',
        source_kind='program',frontend=front,statements=statements,
        notes=('Stage 725: separat kompiliertes Programme-Objekt ohne EXE-Zustand.',),
        warnings=tuple(front.preprocessor_warnings))
