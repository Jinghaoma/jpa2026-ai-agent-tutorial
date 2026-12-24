"""
V3：会話履歴の保持

概要：
ユーザーとLLMの発言をmessagesに保存し、文脈を維持しながら対話します。

前バージョンから追加・変更した要素：
・V2の対話ループに会話履歴を追加しました。
・確認用として、モデルに送信した履歴全体も表示します。
"""

from openrouter import OpenRouter

# OpenRouter公式SDKのクライアントを作成します。
client = OpenRouter(
    api_key="ここをAPI-Keyに書き換えてください",
)

# ユーザーとアシスタントの発言を順番に保存します。
messages = []

while True:
    user_input = input("\nあなた：")

    # 新しいユーザー発言を履歴に追加します。
    messages.append({"role": "user","content": user_input})

    # 会話履歴全体をモデルに送信します。
    resp = client.chat.send(
        model="deepseek/deepseek-v4-flash-0731",
        messages=messages,
    )

    # 応答と、今回送信した履歴を確認用に表示します。
    print(resp.choices[0].message.content)
    print(f"今回の入力内容は{messages}")

    # モデルの応答も次回のために履歴へ追加します。
    messages.append({"role": "assistant", "content": resp.choices[0].message.content})
