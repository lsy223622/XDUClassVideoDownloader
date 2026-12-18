# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['WebUI.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('ffmpeg_min.exe', '.'),
        ('xduclassvideodownloader/web/static', 'xduclassvideodownloader/web/static'),
    ],
    hiddenimports=[],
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
    a.zipfiles,
    a.datas,
    [('X utf8', None, 'OPTION')],
    name='WebUI',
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
