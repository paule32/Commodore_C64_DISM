# -*- mode: python ; coding: utf-8 -*-
# -------------------------------------------------------------------------------------
# Stage ASM 9: PyInstaller/QtWebEngine deployment fix.
# Build from this directory with:
#     py -m PyInstaller --clean --noconfirm d64_dism.spec
# -------------------------------------------------------------------------------------
from pathlib import Path
import shutil

ROOT        = Path(SPECPATH).resolve()
BUNDLE_NAME = "d64_dism"

# -------------------------------------------------------------------------------------
# PyInstaller 6 stores normal datas/binaries inside the onedir contents
# directory ("_internal" by default). The following user-facing resources
# must stay next to d64_dism.exe instead, so they are intentionally NOT added
# to Analysis(datas=...). They are copied to the bundle root after COLLECT.
# -------------------------------------------------------------------------------------
external_root_items = (
    (ROOT / "start.exe", "start.exe"),
    (ROOT / "d64_workstation_runner.exe", "./_internal/d64_workstation_runner.exe"),
    (ROOT / "libd64_qt5.dll"            , "./_internal/libd64_qt5.dll"),
    
    (ROOT / "examples"  , "examples"),
    (ROOT / "help"      , "./_internal/help"),
    
    (ROOT / "licenses"  , "licenses"),
    (ROOT / "locales"   , "locales"),
    
    (ROOT / "data/agent_0001_example.json", "data/agent_0001_example.json"),
    (ROOT / "data/mathjax", "data/mathjax"),
    (ROOT / "data/agent_0002_geometrie.pl", "data/agent_0002_geometrie.pl"),
    (ROOT / "data/agent_0003_testbild.png", "data/agent_0003_testbild.png"),

    (ROOT / "data/dbase.mo"               , "data/dbase.mo"),
    (ROOT / "data/dbase.po"               , "data/dbase.po"),

    (ROOT / "data/doxygen.mo"             , "data/doxygen.mo"),
    (ROOT / "data/doxygen.po"             , "data/doxygen.po"),

    (ROOT / "data/loader.gif"             , "data/loader.gif"),
    (ROOT / "data/pruefung.json"          , "data/pruefung.json"),
    (ROOT / "data/README.txt"             , "data/README.txt"),
    (ROOT / "data/shapes.png"             , "data/shapes.png"),

    (ROOT / "data/woerter.dbf"            , "data/woerter.dbf"),
    
    (ROOT / "periodic_elements.json"      , "./_internal/periodic_elements.json"),
    (ROOT / "C64Pro.petscii.json"         , "./_internal/C64Pro.petscii.json")
)

for source, _target in external_root_items:
    if not source.exists():
        raise FileNotFoundError(
            f"Required external bundle item is missing: {source}"
        )

# -------------------------------------------------------------------------------------
# Remaining bundled resources are PyInstaller-managed and therefore live
# below _internal in an onedir build.
# -------------------------------------------------------------------------------------
datas = []

# -------------------------------------------------------------------------------------
# Preserve the user's original animation; no generated replacement GIF.
# -------------------------------------------------------------------------------------
loader_gif = ROOT / "data" / "loader.gif"
if loader_gif.is_file():
    datas.append((str(loader_gif), "data"))
else:
    print("WARNING: data/loader.gif missing; no bundled preloader animation.")
for source, target in (
    (ROOT / "runtime"   / "graphics", "runtime/graphics"),
    (ROOT / "runtime"   / "pascal" / "test", "runtime/pascal/test"),
    (ROOT / "c64c"      / "include", "c64c/include"),
):
    if source.exists():
        datas.append((str(source), target))

binaries = []
for filename in (
    "d64qt5.dll",
    "libgcc_s_dw2-1.dll",
    "libstdc++-6.dll",
    "libwinpthread-1.dll",
):
    source = ROOT / filename
    if source.is_file():
        binaries.append((str(source), "."))

odbc_bridge = ROOT / "odbc_bitness_bridge.ps1"
if odbc_bridge.is_file():
    datas.append((str(odbc_bridge), "."))

font_file = ROOT / "C64Pro.ttf"
if font_file.is_file():
    datas.append((str(font_file), "."))

# -------------------------------------------------------------------------------------
# Stage ASM 53: Wenn der Benutzer eine lizenzierte C64-Pro-Mono-Datei lokal
# neben das Projekt legt, wird sie automatisch in den PyInstaller-Build
# uebernommen. Das Projekt selbst verteilt keine Fontdatei.
# -------------------------------------------------------------------------------------
for mono_name in (
    "C64ProMono.ttf",
    "C64 Pro Mono.ttf",
    "C64ProMono.otf",
    "C64 Pro Mono.otf",
):
    mono_font = ROOT / mono_name
    if mono_font.is_file():
        datas.append((str(mono_font), "."))
        break

# -------------------------------------------------------------------------------------
# Explicit imports force PyInstaller's official PyQt5/QtWebEngine hooks to run,
# which collect QtWebEngineProcess.exe, ICU/resources .pak files and locales.
# -------------------------------------------------------------------------------------
hiddenimports = [
    "math_solver_dock",
    "math_solver_engine",
    "math_solver_system",
    "math_solver_inequality",
    "math_solver_calculus",
    "math_solver_ode",
    "math_solver_periodic",
    "math_solver_fraction_decimal",
    "math_solver_fractions",
    "math_solver_rational",
    "math_solver_partial",
    "math_solver_rational_equation",
    "math_solver_rational_inequality",
    "math_solver_rational_inequality_system",
    "math_solver_coupled_rational",
    "math_solver_nonlinear_rational",
    "math_solver_polynomial_range",
    "math_solver_independent_rational",
    "math_solver_overlapping_rational",
    "math_solver_multistage_rational",
    "math_solver_adaptive_rational",
    "math_solver_facts",
    "math_solver_html",
    "math_solver_formula_text",
    "math_solver_clipboard",
    "PyQt5.QtSvg",
    "math_solver_path_optimizer",
    "math_solver_worker",
    "sympy",
    "splash_animation_bridge",
    "examples.splash_animation_worker",
    "PyQt5.QtWebEngineWidgets",
    "PyQt5.QtWebEngineCore",
    "PyQt5.QtWebEngine",
    "agent_0002_training",
    "agent_0002_semantic",
    "agent_0002_hybrid",
    "agent_0002_neural_gui",
    "numpy",
    
    # ---------------------------------------------------------------------------------
    # Stage ASM 22: pyodbc is imported optionally at runtime. Listing Windows
    # DSNs works without it, but Test/Connect needs the compiled extension in
    # a frozen build.
    # ---------------------------------------------------------------------------------
    "pyodbc",
    
    # ---------------------------------------------------------------------------------
    # Stage ASM 50: optional at runtime from the C64 final image stage.
    # ---------------------------------------------------------------------------------
    "c64packer",
    
    # ---------------------------------------------------------------------------------
    # Stage 409: runtime-imported D64 image writer for sprite dependencies.
    # ---------------------------------------------------------------------------------
    "c64_d64_disk",
    "c64_vice_assets",
    
    # ---------------------------------------------------------------------------------
    # Stage 416: 16-Farben-Bitmap-Sprite-Editor und Binärformat.
    # ---------------------------------------------------------------------------------
    "c64_software_sprite",
    "c64_bitmap_sprite",
    "c64_bitmap_sprite_editor",
]

a = Analysis(
    [str(ROOT / "__main__.py")],
    pathex          = [str(ROOT)],
    binaries        = binaries,
    datas           = datas,
    hiddenimports   = hiddenimports,
    hookspath       = [],
    hooksconfig     = {},
    runtime_hooks   = [str(ROOT / "pyi_rth_d64_qtwebengine.py") if (ROOT / "pyi_rth_d64_qtwebengine.py").is_file() else str(ROOT / "examples" / "dbase" / "pyi_rth_d64_qtwebengine.py")],
    excludes        = [],
    noarchive       = False,
    optimize        = 0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name=BUNDLE_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    # ---------------------------------------------------------------------------------
    # Do not UPX-compress Qt/Chromium binaries. Native WebEngine helpers and
    # plugins are particularly sensitive to binary post-processing on Windows.
    # ---------------------------------------------------------------------------------
    upx                         = False,
    console                     = True,
    disable_windowed_traceback  = False,
    argv_emulation              = False,
    target_arch                 = None,
    codesign_identity           = None,
    entitlements_file           = None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip       = False,
    upx         = False,
    upx_exclude = ["Qt*.dll", "*QtWebEngineProcess.exe", "PyQt5\\*.pyd"],
    name        = BUNDLE_NAME,
)

# -------------------------------------------------------------------------------------
# PyInstaller 6 deliberately places Analysis datas in the contents directory
# (_internal by default). These four items are meant to be user-visible and
# editable next to d64_dism.exe, so mirror them into the outer onedir folder
# only after COLLECT has finished creating the bundle.
# -------------------------------------------------------------------------------------
bundle_root = Path(DISTPATH).resolve() / BUNDLE_NAME


def _copy_external_root_item(source: Path, relative_target: str) -> None:
    target = bundle_root / relative_target

    if source.is_dir():
        # Mirror exactly; remove stale files from an older build first.
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(source, target)
        return

    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


for source, relative_target in external_root_items:
    _copy_external_root_item(source, relative_target)


# Stage 727: copy a locally provided C64 character ROM, never require or redistribute it.
character_rom = ROOT / "data" / "chargen-01.bin"
if character_rom.is_file():
    _copy_external_root_item(character_rom, "data/chargen-01.bin")


# Stage 749: seed Agent 0002 files without replacing previously trained data.
# Do not mirror this directory using _copy_external_root_item (which deletes it).
for source in sorted((ROOT / "data").glob("agent_0002_*.json")):
    target = bundle_root / "data" / source.name
    if not target.exists():
        _copy_external_root_item(source, "data/" + source.name)
for source in sorted((ROOT / "data" / "0002").rglob("*.pl")):
    relative = source.relative_to(ROOT).as_posix()
    if not (bundle_root / relative).exists():
        _copy_external_root_item(source, relative)

# Stage 762: seed neural demonstration data, never replace local feedback/models.
for pattern in ("training.json", "model.npz"):
    for source in sorted((ROOT / "data" / "0002" / "neural").rglob(pattern)):
        relative = source.relative_to(ROOT).as_posix()
        if not (bundle_root / relative).exists():
            _copy_external_root_item(source, relative)
