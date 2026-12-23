"""ネットワークも本物の API キーも使わない配布用テスト。"""

import io
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import agent
import brave_search_tool
import workshop


def lesson(n, *lines, flags=(), success=True):
    """展開先以外の場所から起動し、既存のファイルに影響がないことも確認する。"""
    env = {k: v for k, v in os.environ.items() if k.upper() in {
        "SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP", "COMSPEC", "PATHEXT", "LANG"
    }}
    env.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory() as work:
        file = Path(work) / "ノート.txt"
        file.write_text("keep", encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "run.py"), str(n), *flags],
            input="\n".join([*lines, "", ""]), encoding="utf-8", capture_output=True,
            timeout=15, cwd=work, env=env,
        )
        if (result.returncode == 0) != success:
            raise AssertionError(result.stdout + result.stderr)
        if file.read_text(encoding="utf-8") != "keep" or list(Path(work).iterdir()) != [file]:
            raise AssertionError("作業場所に予期しない変更があります。")
        return result.stdout + result.stderr


class Lessons(unittest.TestCase):
    def test_intro(self):
        self.assertIn("こんにちは！", lesson(0))
        self.assertIn("こんにちは！", lesson(1, "こんにちは"))

    def test_memory(self):
        questions = ("1+1=?", "さらに+1は？")
        self.assertIn("どの数に", lesson(2, *questions))
        self.assertIn("AI > 3", lesson(3, *questions))

    def test_temporary_note(self):
        self.assertIn("一時ファイルの内容 > こんにちは", lesson(4))

    def test_verification(self):
        self.assertNotIn(agent.READ, lesson(5, "書く: 明日の実験"))
        self.assertIn("ノートの内容 = 明日の実験", lesson(6, "書く: 明日の実験"))

    def test_search_skill(self):
        plain, skill = (lesson(i, "検索: 会話履歴") for i in (7, 8))
        self.assertIn("演習用の模擬結果", plain)
        for output in (plain, skill):
            self.assertIn("V3 は過去の質問と応答も送ります", output)
        self.assertNotIn(agent.SKILL, plain)
        self.assertLess(skill.index(agent.SKILL), skill.index("演習用の模擬結果"))
        self.assertNotIn(agent.SKILL, lesson(8, "読む"))

    def test_delete_demo(self):
        self.assertIn("ノートなし", lesson(9, "疲れた", "読む"))
        self.assertIn("オフライン", lesson(9, flags=("--live",), success=False))

    def test_human_approval(self):
        for reply in ("2", "", "はい"):
            output = lesson(10, "疲れた", reply, "読む", "1")
            self.assertIn("拒否しました", output)
            self.assertIn("ノートの内容 = 練習用のメモ", output)
        self.assertIn("ノートなし", lesson(10, "疲れた", "1", "読む", "1"))

    def test_model_switch(self):
        self.assertNotIn(agent.DELETE, lesson(11, "疲れた"))
        self.assertIn("ノートの内容 = テスト", lesson(11, "書く: テスト", "1", "1"))
        self.assertIn("OPENROUTER_MODEL", lesson(0, flags=("--live",), success=False))

    def test_only_virtual_note(self):
        note = agent.Notebook()
        for invalid in ("type other.txt", "type ノート.txt\n読む", "echo 内容>別.txt", agent.DELETE):
            with self.assertRaises(ValueError):
                note.apply(invalid)
        self.assertEqual(note.text, "練習用のメモ")

    def test_search_refusal(self):
        with patch.object(agent, "make_sender", return_value=lambda msgs: "検索: 会話履歴"), \
                patch.object(agent, "ask", side_effect=["調べて", "2", ""]), \
                patch.object(agent, "search") as search, redirect_stdout(io.StringIO()):
            agent.run(web=True)
            search.assert_not_called()

    def test_limit(self):
        with patch.object(agent, "make_sender") as sender, \
                patch.object(agent, "ask", side_effect=["読む", ""]), redirect_stdout(io.StringIO()):
            sender.return_value.return_value = "コマンド: type ノート.txt"
            agent.run()
            self.assertEqual(sender.return_value.call_count, agent.LIMIT)

    def test_brave_response_without_network(self):
        with patch.object(brave_search_tool, "key", return_value="test"), \
                patch.object(brave_search_tool, "HTTPSConnection") as conn:
            response = conn.return_value.getresponse.return_value
            response.status = 200
            response.read.return_value = b'{"web":{"results":[{"title":"Lab","url":"https://example.org"}]}}'
            self.assertIn("Lab", brave_search_tool.search("会話履歴"))
            self.assertTrue(conn.return_value.request.call_args.args[1].startswith("/res/v1/web/search?q="))
            response.status = 302
            with self.assertRaises(RuntimeError):
                brave_search_tool.search("試行")

    def test_model_id_without_network(self):
        import types
        from unittest.mock import MagicMock
        fake = MagicMock()
        fake.OpenRouter.return_value.chat.send.return_value.choices = [
            types.SimpleNamespace(message=types.SimpleNamespace(content="了解"))
        ]
        with patch.dict(sys.modules, {"openrouter": fake}), \
                patch.object(sys, "argv", ["V11", "--live", "--model", "example/model"]), \
                patch.object(workshop, "key", return_value="test"), redirect_stdout(io.StringIO()):
            send = workshop.make_sender(None, switch_model=True)
            self.assertEqual(send([{"role": "user", "content": "例"}]), "了解")
            self.assertEqual(fake.OpenRouter.return_value.chat.send.call_args.kwargs["model"], "example/model")


if __name__ == "__main__":
    unittest.main()
