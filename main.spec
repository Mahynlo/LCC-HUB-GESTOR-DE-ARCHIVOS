# -*- mode: python ; coding: utf-8 -*-

# Datos a incluir en el ejecutable
datas = [
    ('data', 'data'),
    ('assets', 'assets'),
    ('storage', 'storage'),
    ('ayuda', 'ayuda'),
]

# Binarios adicionales (si son necesarios)
binaries = []

# Importaciones ocultas necesarias para Flet y dependencias
hiddenimports = [
    'flet_core',
    'flet_runtime',
    'flet',
    'pandas',
    'openpyxl',
    'xlrd',
    'tabulate',
    'app',
    'app.columna_izquierda',
    'app.estado',
    'app.handlers_comparador',
    'app.handlers_extractor',
    'app.tabs_principales',
    'handlers',
    'handlers.extraccion',
    'handlers.operaciones_basicas',
    'ui',
    'ui.columna_izquierda',
    'ui.tab_buscador',
    'ui.tab_cargar_oficiales',
    'ui.tab_extractor',
    'ui.tabs_assembler',
    'ui.tabs',
    'ui.buscador',
    'ui.buscador.busqueda',
    'ui.buscador.exportacion',
    'ui.buscador.tarjeta_alumno',
    'ui.extractor',
    'ui.extractor.campos',
    'ui.extractor.handlers_carga',
    'ui.extractor.secciones',
    'ui.extractor.tab_principal',
    'ui.tabs',
    'ui.tabs.tab_comparar',
    'ui.tabs.tab_limpiar',
    'ui.tabs.tab_ordenar',
    'ui.tabs.utilidades',
    'utils',
    'utils.database',
    'utils.file_reader',
    'utils.notificaciones',
    'utils.paths',
    'utils.storage',
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='LCCHub_DataManager',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets\\icon_lcchub.ico',
)