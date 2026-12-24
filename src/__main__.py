# PyInstaller entry point; keep the IDE imports behind the splash dispatcher.
import sys
if __name__ == '__main__' and sys.argv[1:2] == ['--d64-math-solver-worker']:
    from math_solver_worker import main as _solver_worker_main
    raise SystemExit(_solver_worker_main())

from examples.__main__ import main

if __name__ == '__main__':
    raise SystemExit(main())
