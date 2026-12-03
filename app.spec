# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['app.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=['cryptography.hazmat.primitives.ciphers.aead'],
    hookspath=[],
    runtime_hooks=[],
    excludes=['numpy', 'pandas', 'matplotlib'],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(pyz, a.scripts, [], exclude_binaries=True,
          name='Bilal-Charni-Portfolio', debug=False, strip=False,
          upx=False, console=False)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False,
               name='Bilal-Charni-Portfolio')
app = BUNDLE(
    coll,
    name='Bilal-Charni-Portfolio.app',
    icon=None,
    bundle_identifier='fr.bilalcharni.portfolio',
    info_plist={
        'CFBundleName': 'Bilal Charni Portfolio',
        'CFBundleShortVersionString': '1.0.0',
        'NSHighResolutionCapable': True,
        'LSMinimumSystemVersion': '11.0',
    },
)