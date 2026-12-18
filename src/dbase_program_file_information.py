# -*- coding: utf-8 -*-
"""Stage 710: read-only metadata for saved dBASE program files."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import os
from pathlib import Path
import re
import stat


@dataclass(frozen=True)
class ProgramFileInformation:
    title: str
    path: str
    size: str = "—"
    rights: tuple[str, ...] = ("Nicht verfügbar",)
    created: str = "—"
    modified: str = "—"
    lines: str = "—"
    procedures: str = "—"
    functions: str = "—"
    classes: str = "—"
    error: str = ""


# Tolerant lexical scan, also usable on unfinished source code. Quotes are
# consumed before comment markers can be interpreted inside them. Mask comments
# and strings (but preserve newlines and a non-whitespace quote sentinel).
_TOKEN = re.compile(
    r"(?P<quote>\"(?:\"\"|\\[^\r\n]|[^\"\r\n\\])*(?:\"|(?=\r|\n|\Z))|"
    r"'(?:''|\\[^\r\n]|[^'\r\n\\])*(?:'|(?=\r|\n|\Z)))|"
    r"(?P<comment>/\*[\s\S]*?(?:\*/|\Z)|//[^\r\n]*|&&[^\r\n]*|\*\*[^\r\n]*|^[ \t]*\*[^\r\n]*)",
    re.MULTILINE,
)
_DECL = re.compile(
    r"^[ \t]*(?:(?:PUBLIC|PRIVATE|PROTECTED|STATIC|VIRTUAL|OVERRIDE|EXPORT)\s+)*"
    r"(PROCEDURE|FUNCTION|CLASS)[ \t]+[A-Za-z_][A-Za-z_0-9]*\b",
    re.IGNORECASE | re.MULTILINE,
)


def source_statistics(source: str) -> tuple[int, int, int, int]:
    """Physical lines and declaration counts, not expanded includes/macros."""
    source = source.replace("\r\n", "\n").replace("\r", "\n")
    lines = source.count("\n") + int(bool(source) and not source.endswith("\n"))
    def mask(match):
        value = match.group()
        blank = re.sub(r"[^\n]", " ", value)
        return ("@" + blank[1:]) if match.lastgroup == "quote" else blank
    cleaned = _TOKEN.sub(mask, source)
    counts = dict(PROCEDURE=0, FUNCTION=0, CLASS=0)
    for match in _DECL.finditer(cleaned):
        counts[match.group(1).upper()] += 1
    return lines, counts["PROCEDURE"], counts["FUNCTION"], counts["CLASS"]


def decode_program_source(raw: bytes) -> str:
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="replace")


def _timestamp(value: float | None) -> str:
    if value is None:
        return "Nicht verfügbar"
    try:
        return datetime.fromtimestamp(value).strftime("%d.%m.%Y %H:%M:%S")
    except (OSError, OverflowError, ValueError):
        return "Nicht verfügbar"


def _posix_owner_rights(st) -> tuple[str, ...]:
    try:
        import pwd
        owner = pwd.getpwuid(st.st_uid).pw_name
    except (ImportError, KeyError, OSError):
        owner = str(st.st_uid)
    return (f"Eigentümer: {owner} (POSIX-Modusbits)",) + tuple(
        f"{label}: {'Ja' if st.st_mode & bit else 'Nein'}"
        for label, bit in (("Lesen", stat.S_IRUSR), ("Schreiben", stat.S_IWUSR),
                           ("Ausführen", stat.S_IXUSR))
    )


def _windows_owner_rights(path: Path) -> tuple[str, ...]:
    """Query file owner SID and DACL, not the current process's access flags.

    GetEffectiveRightsFromAcl is a DACL estimate, not an AccessCheck on an
    actual owner token (privileges, share permissions etc. are not included).
    """
    import ctypes as c
    from ctypes import wintypes as w
    adv = c.WinDLL("advapi32", use_last_error=True)
    kernel = c.WinDLL("kernel32", use_last_error=True)
    ptr = c.c_void_p
    dword = w.DWORD
    class Trustee(c.Structure):
        _fields_ = [("pMultipleTrustee", ptr), ("MultipleTrusteeOperation", c.c_int),
                    ("TrusteeForm", c.c_int), ("TrusteeType", c.c_int), ("ptstrName", ptr)]
    get_security = adv.GetNamedSecurityInfoW
    get_security.argtypes = [w.LPCWSTR, c.c_int, dword, c.POINTER(ptr),
                             c.POINTER(ptr), c.POINTER(ptr), c.POINTER(ptr), c.POINTER(ptr)]
    get_security.restype = dword
    effective = adv.GetEffectiveRightsFromAclW
    effective.argtypes = [ptr, c.POINTER(Trustee), c.POINTER(dword)]
    effective.restype = dword
    lookup = adv.LookupAccountSidW
    lookup.argtypes = [w.LPCWSTR, ptr, w.LPWSTR, c.POINTER(dword),
                       w.LPWSTR, c.POINTER(dword), c.POINTER(dword)]
    lookup.restype = w.BOOL
    sid_to_string = adv.ConvertSidToStringSidW
    sid_to_string.argtypes = [ptr, c.POINTER(ptr)]
    sid_to_string.restype = w.BOOL
    free = kernel.LocalFree
    free.argtypes = [ptr]
    free.restype = ptr
    owner, acl, descriptor = ptr(), ptr(), ptr()
    error = get_security(str(path), 1, 0x1 | 0x4, c.byref(owner), None,
                         c.byref(acl), None, c.byref(descriptor))
    try:
        if error or not owner.value:
            return (f"Eigentümerrechte nicht verfügbar (Win32: {error})",)
        name_len, domain_len, sid_type = dword(), dword(), dword()
        lookup(None, owner, None, c.byref(name_len), None, c.byref(domain_len), c.byref(sid_type))
        name = c.create_unicode_buffer(max(1, name_len.value))
        domain = c.create_unicode_buffer(max(1, domain_len.value))
        if lookup(None, owner, name, c.byref(name_len), domain, c.byref(domain_len), c.byref(sid_type)):
            label = (domain.value + "\\" if domain.value else "") + name.value
        else:
            sid_string = ptr()
            if sid_to_string(owner, c.byref(sid_string)):
                try:
                    label = c.wstring_at(sid_string)
                finally:
                    free(sid_string)
            else:
                label = "Unbekannt"
        result = (f"Eigentümer: {label}", "DACL-Auswertung (keine Token-Prüfung)")
        if acl.value:
            trustee = Trustee(None, 0, 0, 0, owner.value)  # TRUSTEE_IS_SID
            mask = dword()
            error = effective(acl, c.byref(trustee), c.byref(mask))
            if error:
                return result + (f"Rechte nicht verfügbar (Win32: {error})",)
            rights = mask.value
        else:
            rights = 0x1F01FF  # NULL DACL: unrestricted by the DACL
        # Map generic access flags to file-specific masks, if present.
        for flag, specific in ((0x80000000, 0x120089), (0x40000000, 0x120116),
                               (0x20000000, 0x1200A0), (0x10000000, 0x1F01FF)):
            if rights & flag:
                rights |= specific
        return result + tuple(f"{name}: {'Ja' if rights & bit else 'Nein'}" for name, bit in (
            ("Lesen (Dateidaten)", 0x1), ("Schreiben (Dateidaten)", 0x2),
            ("Anhängen", 0x4), ("Ausführen", 0x20), ("Löschen", 0x10000),
            ("Rechte lesen", 0x20000), ("Rechte ändern", 0x40000),
            ("Eigentümer ändern", 0x80000)))
    finally:
        if descriptor.value:
            free(descriptor)


def read_program_file_information(title: str, path_value: str) -> ProgramFileInformation:
    if not path_value:
        return ProgramFileInformation(title, "Noch nicht gespeichert", error="Kein Dateipfad vorhanden.")
    path = Path(path_value)
    try:
        path = path.expanduser().absolute()
        st = path.stat()
        if not stat.S_ISREG(st.st_mode):
            raise OSError("Keine reguläre Datei")
    except (OSError, ValueError) as exc:
        return ProgramFileInformation(path.name or title, str(path), error=f"Datei nicht verfügbar: {exc}")
    birth = getattr(st, "st_birthtime", None)
    if birth is None and os.name == "nt":
        birth = st.st_ctime  # older Windows Python only
    try:
        rights = _windows_owner_rights(path) if os.name == "nt" else _posix_owner_rights(st)
    except (OSError, ValueError, AttributeError) as exc:
        rights = (f"Eigentümerrechte nicht verfügbar: {exc}",)
    values = dict(title=path.name or title, path=str(path), size=f"{st.st_size:,} Bytes".replace(",", "."),
                  rights=rights, created=_timestamp(birth), modified=_timestamp(st.st_mtime))
    try:
        counts = source_statistics(decode_program_source(path.read_bytes()))
    except (OSError, UnicodeError, ValueError) as exc:
        return ProgramFileInformation(**values, error=f"Quelltext nicht lesbar: {exc}")
    return ProgramFileInformation(**values, **dict(zip(("lines", "procedures", "functions", "classes"), map(str, counts))))
