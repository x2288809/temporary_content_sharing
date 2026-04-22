# -*- mode: python ; coding: utf-8 -*-
import os
import sys

# 修复 __file__ 未定义问题：通过 sys.argv[0] 获取 spec 文件路径
if '__file__' not in locals():
    __file__ = sys.argv[0]
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

block_cipher = None

a = Analysis(
    ['app.py'],
    pathex=[BASE_DIR],  # 把当前目录加入搜索路径
    binaries=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['androguard'],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='temp_text_server',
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
    icon=os.path.join(BASE_DIR, 'icon.ico')
)