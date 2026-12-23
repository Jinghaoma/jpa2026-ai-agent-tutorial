"""番号で教材を起動する。例　python run.py 3"""

import runpy
import sys
from pathlib import Path

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in {str(i) for i in range(12)}:
        raise SystemExit("使い方　python run.py 0〜11の番号 [--live]")
    level = int(sys.argv.pop(1))
    if level in (4, 9) and sys.argv[1:]:
        raise SystemExit("V4 と V9 はオフライン演習です。番号だけで起動してください。")
    folder = Path(__file__).resolve().parent / "code"
    (lesson,) = folder.glob(f"V{level}-*.py")
    sys.path.insert(0, str(folder))
    runpy.run_path(str(lesson), run_name="__main__")
