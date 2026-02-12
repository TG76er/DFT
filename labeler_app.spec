# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Asset Labeler GUI application.
Creates a standalone executable with all dependencies bundled.
"""

a = Analysis(
    ['app.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('standard_tags.txt', '.'),
        ('core', 'core'),
        ('ui', 'ui'),
    ],
    hiddenimports=['core.db', 'core.importers', 'core.utils', 'core.previews', 'ui.main_window', 'ui.asset_model'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludedimports=[],
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=None)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='AssetLabeler',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='AssetLabeler',
)
