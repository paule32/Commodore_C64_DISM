#!/usr/bin/env bash
set -euo pipefail
# Stage 675: libd64_console.dll has been merged into libd64_qt5.dll.
# Compatibility command for existing build scripts; creates ONLY the Qt5 DLL.
[[ "${MSYSTEM:-}" == MINGW64 ]] || { echo 'Use MSYS2 MINGW64' >&2; exit 1; }
exec bash "$(dirname "$0")/../../d64qt5/build.sh"
