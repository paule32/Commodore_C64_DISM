"""Stage 720: validate the actual freshly linked DLL, not just its DEF file."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pascal_console_dependencies import validate_console_library
from d64dbase.native_runtime_deploy import REQUIRED_EXPORTS


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    dll = Path(args[0]) if args else ROOT / 'd64qt5/release/libd64_qt5.dll'
    error = validate_console_library(dll, 0x14c, REQUIRED_EXPORTS)
    if error:
        print(f'FEHLER: {dll.resolve()}: {error}', file=sys.stderr)
        return 1
    print(f'PE32 Runtime-Exporte OK: {dll.resolve()} (jit_vmt_inherit_abi vorhanden)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
