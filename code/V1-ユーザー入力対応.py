"""V1　メッセージの内容をキーボードから受け取る。"""

from workshop import ask, example_chat, make_sender, visible

if __name__ == "__main__":
    send = make_sender(example_chat)
    user_input = ask()
    if user_input:
        messages = [{"role": "user", "content": user_input}]
        print("AI >", visible(send(messages)))
