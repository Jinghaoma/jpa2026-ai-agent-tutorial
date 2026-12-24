"""配布前の確認用。API の呼び出しやモデルのコマンド実行は行わない。"""

import ast
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code"
PLACEHOLDER = "ここをAPI-Keyに書き換えてください"


def lesson(n):
    (script,) = CODE.glob(f"V{n:02d}-*.py")
    return script


class WorkshopTests(unittest.TestCase):
    def test_lesson_filename_order(self):
        names = sorted(p.name for p in CODE.glob("V*.py"))
        self.assertEqual(names, [lesson(n).name for n in range(12)])

    def test_scripts_compile(self):
        for script in [ROOT / "run.py", *CODE.glob("*.py")]:
            with self.subTest(file=script.name):
                compile(script.read_bytes(), str(script), "exec")

    def test_api_key_placeholders(self):
        for n in range(12):
            with self.subTest(version=n):
                tree = ast.parse(lesson(n).read_bytes())
                calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
                clients = [c for c in calls if ast.unparse(c.func) == "OpenRouter"]
                sends = [c for c in calls if ast.unparse(c.func) == "client.chat.send"]
                if n == 4:
                    self.assertFalse(clients or sends)
                    continue
                self.assertEqual(len(clients), 1)
                keys = [k.value for k in clients[0].keywords if k.arg == "api_key"]
                self.assertEqual(len(keys), 1)
                self.assertIsInstance(keys[0], ast.Constant)
                self.assertTrue(keys[0].value == PLACEHOLDER, "配布前に API キーを取り除いてください。")
                self.assertEqual(len(sends), 1)
                self.assertTrue({"messages", "model"} <= {k.arg for k in sends[0].keywords})

    def test_launcher_requires_key(self):
        # キーを記入済みの作業コピーでは、教材を起動しない。
        if PLACEHOLDER not in lesson(0).read_text(encoding="utf-8"):
            self.skipTest("設定済みの教材は実行しません。")
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "run.py", "0"],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=10,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("OpenRouter API キー", proc.stderr)

    def test_search_materials(self):
        self.assertTrue((CODE / "brave_search_tool.py").is_file())
        skill = CODE / "skills" / "brave-search" / "SKILL.md"
        self.assertIn("Brave Search API.txt", skill.read_text(encoding="utf-8"))
        self.assertIn(r"code\skills\brave-search\SKILL.md", lesson(8).read_text(encoding="utf-8"))

    def test_local_links(self):
        for doc in [ROOT / "README.md", ROOT / "NOTICE.md", ROOT / "docs" / "guide.md"]:
            text = doc.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((doc.parent / link).exists(), link)


if __name__ == "__main__":
    unittest.main()
