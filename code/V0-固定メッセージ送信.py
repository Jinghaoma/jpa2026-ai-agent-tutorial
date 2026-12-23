"""V0　固定メッセージを 1 回送る。接続先の切り替えは workshop.py にまとめた。"""

from workshop import example_chat, make_sender, visible

if __name__ == "__main__":
    send = make_sender(example_chat)
    messages = [{"role": "user", "content": "こんにちは"}]
    print("AI >", visible(send(messages)))
