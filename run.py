"""番号で講習のスクリプトを選ぶ。例　python run.py 3"""

import argparse
import runpy
import sys
from pathlib import Path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="講習の Python 教材を実行します。")
    parser.add_argument("level", type=int, choices=range(12), help="V0〜V11 の番号")
    level = parser.parse_args().level
    root = Path(__file__).resolve().parent
    folder = root / "code"
    (lesson,) = folder.glob(f"V{level:02d}-*.py")
    if level != 4 and "ここをAPI-Keyに書き換えてください" in lesson.read_text(encoding="utf-8"):
        raise SystemExit(f"code/{lesson.name} の api_key にご自身の OpenRouter API キーを設定してください。")
    if level >= 4 and Path.cwd().resolve() != root:
        raise SystemExit("README.md と run.py があるフォルダーに移動してから実行してください。")
    sys.path.insert(0, str(folder))
    runpy.run_path(str(lesson), run_name="__main__")
