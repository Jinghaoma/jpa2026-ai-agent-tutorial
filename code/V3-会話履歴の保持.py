"""V3　前の質問と応答も含めて送る。V2 と同じ質問を試してみよう。"""

from workshop import ask, example_chat, make_sender, visible

if __name__ == "__main__":
    send = make_sender(example_chat)
    messages = []
    while user_input := ask():
        messages.append({"role": "user", "content": user_input})
        answer = send(messages)
        print("AI >", visible(answer))
        print("今回の入力内容", messages)
        messages.append({"role": "assistant", "content": answer})
