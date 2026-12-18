# PyInstaller entry point; keep the IDE imports behind the splash dispatcher.
from examples.__main__ import main

if __name__ == '__main__':
    raise SystemExit(main())
