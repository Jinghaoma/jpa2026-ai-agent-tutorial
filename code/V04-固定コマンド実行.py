"""
V4：固定コマンド実行

概要：
PythonからWindows CMDの固定コマンドを実行し、ファイルを作成します。

前バージョンから追加・変更した要素：
・V3のLLM対話から一度離れ、subprocessによるコンピュータ操作を追加しました。
・ノート.txtの作成と書き込みを固定コマンドで実演します。
"""

import subprocess
from pathlib import Path

# このファイルの位置から、配布フォルダ（public）を作業場所にします。
project_root = Path(__file__).resolve().parent.parent

# 実行するWindows CMDコマンドを文字列として用意します。
command = r'type nul > "ノート.txt" && echo こんにちは > "ノート.txt"'

# コマンドを実行し、失敗した場合は例外を発生させます。
subprocess.run(command, shell=True, check=True, cwd=project_root)
