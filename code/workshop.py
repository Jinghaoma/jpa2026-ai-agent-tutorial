"""対話教材の共通部分。通常は API 接続を行わず、例示用の応答を返す。"""

import argparse
import getpass
import os
import sys
import unicodedata


def visible(text):
    """応答に含まれる制御文字で端末の表示が書き換わらないようにする。"""
    return "".join(c for c in text if c == "\n" or not unicodedata.category(c).startswith("C"))


def ask(label="\nあなた（空行で終了）> "):
    try:
        return input(label).strip()
    except (EOFError, KeyboardInterrupt):
        return ""


def key(name):
    value = os.environ.get(name, "").strip()
    if not value and sys.stdin.isatty() and sys.stderr.isatty():
        value = getpass.getpass(f"{name}（入力は非表示）> ").strip()
    if not value:
        raise SystemExit(f"{name} が未設定です。外部通信を中止しました。")
    return value


def make_sender(offline, *, switch_model=False):
    """send(messages) を作る。外部通信は --live が付いた場合だけ許可する。"""
    parser = argparse.ArgumentParser(description="AIエージェント入門", allow_abbrev=False)
    parser.add_argument("--live", action="store_true", help="会話を OpenRouter に送信する")
    if switch_model:
        parser.add_argument("--model", help="利用モデルの ID")
    args = parser.parse_args()
    if not args.live:
        if getattr(args, "model", None):
            parser.error("--model は --live と一緒に使います。")
        print("【オフライン演習】応答は教材の固定ルールで生成します。")
        return offline

    model = (getattr(args, "model", None) or os.environ.get("OPENROUTER_MODEL", "")).strip()
    if not model:
        parser.error("OPENROUTER_MODEL に利用可能なモデル ID を指定してください。")
    try:
        from openrouter import OpenRouter
    except ImportError:
        raise SystemExit("先に python -m pip install -r requirements.txt を実行してください。") from None

    print(f"【外部通信あり】OpenRouter / {visible(model)}")
    print("会話とツールの結果を送信します。個人情報や未公開の資料を入力しないでください。")
    client = OpenRouter(api_key=key("OPENROUTER_API_KEY"), timeout_ms=30000)

    def send(messages):
        try:
            response = client.chat.send(model=model, messages=messages, max_tokens=600)
            answer = response.choices[0].message.content
        except Exception as error:
            raise SystemExit(f"モデル呼び出し失敗（{type(error).__name__}）。モデル ID、利用枠、通信を確認してください。") from None
        if not isinstance(answer, str) or not answer.strip():
            raise SystemExit("モデルからテキストが返りませんでした。")
        return answer.strip()

    return send


def example_chat(messages):
    """V2 と V3 に同じ入力を与えて、履歴の効果を比べる。"""
    text = messages[-1]["content"].replace(" ", "").replace("？", "?")
    if text in ("1+1", "1+1?", "1+1=?"):
        return "2"
    if "さらに+1" in text:
        has_two = any(m == {"role": "assistant", "content": "2"} for m in messages[:-1])
        return "3" if has_two else "どの数に 1 を足しますか？"
    if text == "こんにちは":
        return "こんにちは！ 今日は何を試しますか？"
    return "入力を受け取りました。練習例は「1+1=?」と「さらに+1は？」です。"
