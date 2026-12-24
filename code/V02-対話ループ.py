"""
V2：対話ループ

概要：
ユーザー入力とLLMの応答を繰り返し実行する対話ループです。

前バージョンから追加・変更した要素：
・V1の1回限りの対話をwhileループで繰り返せるようにしました。
・この段階では過去の会話内容を保持しません。
"""

from openrouter import OpenRouter

# OpenRouter公式SDKのクライアントを作成します。
client = OpenRouter(
    api_key="ここをAPI-Keyに書き換えてください",
)

# ユーザーが停止するまで対話を繰り返します。
while True:
    user_input = input("\nあなた：")

    # 毎回、現在の入力だけをモデルに送信します。
    resp = client.chat.send(
        model="deepseek/deepseek-v4-flash-0731",
        messages=[{"role": "user","content": user_input}],
    )

    # 生成された応答本文を表示します。
    print(resp.choices[0].message.content)
