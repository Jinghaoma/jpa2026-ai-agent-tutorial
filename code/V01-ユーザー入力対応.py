"""
V1：ユーザー入力対応

概要：
キーボードから入力された内容をLLMに送り、その応答を表示します。

前バージョンから追加・変更した要素：
・V0の固定メッセージを、input関数によるユーザー入力に変更しました。
"""

from openrouter import OpenRouter

# OpenRouter公式SDKのクライアントを作成します。
client = OpenRouter(
    api_key="ここをAPI-Keyに書き換えてください",
)

# ユーザーから1回分の入力を受け取ります。
user_input = input("\nあなた：")

# 入力内容をモデルに送信します。
resp = client.chat.send(
    model="deepseek/deepseek-v4-flash-0731",
    messages=[{"role": "user","content": user_input}],
)


# 生成された応答本文を表示します。
print(resp.choices[0].message.content)
