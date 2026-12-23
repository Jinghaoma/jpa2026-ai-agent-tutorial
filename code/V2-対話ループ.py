"""V2　何度でも対話できるが、毎回の送信内容は直近の質問だけ。"""

from workshop import ask, example_chat, make_sender, visible

if __name__ == "__main__":
    send = make_sender(example_chat)
    while user_input := ask():
        messages = [{"role": "user", "content": user_input}]
        print("AI >", visible(send(messages)))
