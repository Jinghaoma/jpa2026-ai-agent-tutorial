"""V4　自分で決めた固定コマンドを、一時フォルダーで一度だけ実行する。"""

import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    with TemporaryDirectory() as folder:
        if os.name == "nt":
            # /d で AutoRun を無効化し、/u で出力を UTF-16 に固定する。
            cmd = Path(os.environ["SystemRoot"]) / "System32" / "cmd.exe"
            command = [str(cmd), "/d", "/u", "/c", "echo こんにちは>ノート.txt"]
            encoding = "utf-16-le"
        else:
            command = [sys.executable, "-I", "-c",
                       "from pathlib import Path; Path('ノート.txt').write_text('こんにちは', encoding='utf-8')"]
            encoding = "utf-8"
        subprocess.run(command, cwd=folder, check=True, timeout=10)
        print("一時ファイルの内容 >", (Path(folder) / "ノート.txt").read_text(encoding=encoding).strip())
    print("練習用の一時フォルダーを片付けました。")


if __name__ == "__main__":
    main()
