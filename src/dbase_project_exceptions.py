"""Stage 718: one packed exception context per statically linked EXE.

The registry is a compile-time snapshot, not mutable global compiler state.
The existing runtime ABI is unchanged. DLL projects keep private contexts.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from hashlib import sha256
import re

BUILTINS = {'exception': ('Exception', 'TObject'),
            'dbexception': ('DbException', 'Exception'),
            'win32exception': ('Win32Exception', 'Exception'),
            'win32fileexception': ('Win32FileException', 'Win32Exception')}
PREFIX = '__dbase_exception_'
MARKER = '__dbase_project718_'
NAMES = tuple(PREFIX+x for x in ('id', 'code', *(g+'_'+f for g in
    ('message','class','object','cstr') for f in ('type','num','ptr','len')), 'objects_head'))
_CURRENT = ContextVar('dbase_project_exception_context', default=None)


def hierarchy(known):
    valid = {}
    for key in sorted(known):
        current, seen = key, set()
        while current != 'exception' and current not in seen:
            seen.add(current)
            current = known.get(current, ('',''))[1].casefold()
        if current == 'exception':
            valid[key] = (*known[key], len(valid)+1)
    return valid


@dataclass(frozen=True)
class ProjectExceptions:
    registry: tuple
    needed: bool
    target: str

    @property
    def fingerprint(self):
        # Only semantic registry changes invalidate other compiled units.
        canonical = tuple((k, p.casefold(), i) for k, n, p, i in self.registry)
        return sha256(repr((canonical, self.needed, self.target)).encode()).hexdigest()[:24]

    @property
    def types(self):
        return {k:(n,p,i) for k,n,p,i in self.registry}


def build_project_registry(sources, *, target='pe32', include_paths=()):
    """sources: iterable of (filename, source), expanded with real preprocessor."""
    from d64dbase.compiler import preprocess_dbase_source, strip_dbase_comments, _DBASE_CLASS_HEAD
    known = dict(BUILTINS)
    declared = {}
    needed = False
    for filename, source in sources:
        expanded = preprocess_dbase_source(source, filename=str(filename), target=target,
                                            include_paths=include_paths).preprocessed_source
        code = strip_dbase_comments(expanded, filename=str(filename))
        # Conservative: never drop a context when a source may require it.
        if re.search(r'(?im)^\s*(?:try\b|throw\b|(?:win32raise|win32fileraise|win32checkfile)\b)', code):
            needed = True
        for line in code.splitlines():
            m = _DBASE_CLASS_HEAD.fullmatch(line)
            if not m:
                continue
            name, parent = m.group(1), m.group(2) or 'TObject'
            key = name.casefold()
            if key in declared and declared[key][1].casefold() != parent.casefold():
                raise ValueError(f'Widerspruechliche Projekt-Basisklasse: {name}')
            declared[key] = (name, parent)
    known.update(declared)
    # Detect cross-unit cycles, including cycles through the Exception root.
    for key in known:
        seen = set()
        current = key
        while current in known:
            if current in seen:
                raise ValueError(f'Zyklische Projekt-Klassenvererbung: {key}')
            seen.add(current)
            current = known[current][1].casefold()
    registry = hierarchy(known)
    return ProjectExceptions(tuple((k,*v) for k,v in registry.items()), needed, target)


@contextmanager
def project_exception_scope(registry, *, owner=False):
    token = _CURRENT.set((registry, bool(owner)))
    try:
        yield
    finally:
        _CURRENT.reset(token)


def current_project_exceptions():
    return _CURRENT.get()


def _rows(text):
    return text.splitlines(keepends=True)


def drop_member_cleanup(assembly):
    """The EXE owner drains the shared object list, never a contributor."""
    from dbase_compact_codegen import _compact_rows
    rows = _rows(assembly)
    start = next((i for i,r in enumerate(rows) if r.strip() == PREFIX+'cleanup_all:'), None)
    if start is None:
        return assembly
    end = next((i+1 for i in range(start+1,len(rows)) if rows[i].strip() == 'ret'), None)
    if end is None:
        raise ValueError('Unvollstaendige Exception-Cleanup-Routine')
    labels = [r.strip()[:-1] for r in rows[start:end] if r.strip().endswith(':')]
    if any(not x.startswith(PREFIX+'cleanup_') for x in labels):
        raise ValueError('Unerwartete Exception-Cleanup-Routine')
    outside = ''.join(rows[:start]+rows[end:])
    if any(re.search(r'\b'+re.escape(x)+r'\b', outside) for x in labels):
        raise ValueError('Exception-Cleanup darf nur im Hauptprogramm aufgerufen werden')
    return _compact_rows(rows, {}, set(range(start,end)), '\n')


def finalize_project_assembly(assembly, registry, *, owner, level='O0'):
    """After optimizers: preserve packed offsets, remove only known state.

    Only actual references become EXTERN; all private slots remain untouched.
    A zero-byte COFF symbol fingerprints the registry and the storage owner.
    """
    from dbase_compact_codegen import _compact_rows
    rows = _rows(assembly)
    section = ''
    definitions = {}
    delete = set()
    is64 = registry.target == 'pe64'
    def reserve(name):
        return 'resq 1' if name.endswith('_num') or (is64 and
                 (name.endswith('_ptr') or name.endswith('_head'))) else 'resd 1'
    for i,r in enumerate(rows):
        s = r.split(';',1)[0].strip().lower()
        if s.startswith('section '):
            section = s.split()[1]
        if s.endswith(':') and s[:-1] in NAMES:
            name = s[:-1]
            j = i+1
            while j < len(rows) and rows[j].strip().startswith('%line '):
                j += 1
            if section != '.bss' or name in definitions or j == len(rows) or rows[j].strip() != reserve(name):
                raise ValueError(f'Unerwartetes Exception-Speicherlayout: {name}')
            definitions[name] = i
            delete.update((i,j))
    # No state is needed if the existing O3 pass proved the local context dead
    # and the project scan did not request a shared context.
    remaining = _compact_rows(rows, {}, delete, '\n')
    words = set(re.findall(r'\b__dbase_exception_[a-z0-9_]+\b', '\n'.join(
        r.split(';',1)[0] for r in remaining.splitlines()), re.I))
    refs = [n for n in NAMES if n in words]
    if refs and not registry.needed:
        # O0 emits an unreachable fallback by default. Keep a context in O0-O2;
        # for O3 fail closed rather than linking an incomplete context.
        if level == 'O3':
            raise ValueError('Exception-Kontext benoetigt, Projektregister neu erstellen')
    active = registry.needed or level != 'O3'
    if owner and active:
        remaining += '\nsection .bss\nglobal '+','.join(NAMES)+'\n' + '\n'.join(
            f'{n}:\n    {reserve(n)}' for n in NAMES) + '\n'
    elif refs:
        remaining += '\nextern '+','.join(refs)+'\n'
    remaining += '\nsection .text\n'+MARKER+registry.fingerprint+('_owner' if owner else '_member')+':\n'
    return remaining


def validate_project_objects(parsed, *, dll=False, expected=None):
    """Reject mixed registries, roles or legacy objects when Stage718 is used."""
    markers = []
    for obj in parsed:
        found = [m.group(1) for name,v in obj.symbols.items() if v is not None
                 and (m := re.search(re.escape(MARKER)+r'([0-9a-f]{24}_(?:owner|member))$', name))]
        markers.append(found)
    if not any(markers):
        return  # legacy standalone / DLL path
    if dll or any(len(m)!=1 for m in markers):
        raise ValueError('Stage 718: alle Projektobjekte neu kompilieren und assemblieren')
    fingerprint = markers[0][0].split('_')[0]
    if any(m[0] != fingerprint+('_owner' if i==0 else '_member') for i,m in enumerate(markers)):
        raise ValueError('Stage 718: abweichendes Exception-Projektregister; alle Dateien neu kompilieren')
    if expected is not None and fingerprint != expected.fingerprint:
        raise ValueError('Stage 718: Exception-Projektregister ist veraltet; alle Dateien neu kompilieren')
    owner_symbols = parsed[0].symbols
    defined = {n for n in NAMES if owner_symbols.get(n) is not None}
    if defined and defined != set(NAMES):
        raise ValueError('Stage 718: unvollstaendiger Exception-Speicherblock')
    if any(rel.symbol in NAMES and rel.symbol not in defined
           for obj in parsed for rel in obj.relocations):
        raise ValueError('Stage 718: Exception-Speicher fehlt im Hauptprogramm; Optimierungsstufen pruefen')
    # All state must be defined exclusively by the owner (if referenced).
    for i,obj in enumerate(parsed):
        if i and any(v is not None and any(n.endswith(s) for s in NAMES)
                     for n,v in obj.symbols.items()):
            raise ValueError('Stage 718: Exception-Zustand mehrfach definiert')
    return fingerprint
