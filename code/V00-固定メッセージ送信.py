"""
V0：固定メッセージ送信

概要：
OpenRouter経由でLLMに固定メッセージを送り、応答を表示する最小構成です。

前バージョンから追加・変更した要素：
・初版として、LLMへのリクエストと応答表示を実装しました。
"""

from openrouter import OpenRouter

# OpenRouter公式SDKのクライアントを作成します。
client = OpenRouter(
    api_key="ここをAPI-Keyに書き換えてください",
)

# 固定した挨拶をモデルに送信します。
resp = client.chat.send(
    model="deepseek/deepseek-v4-flash-0731",
    messages=[{"role": "user", "content": "こんにちは"}],
)

# 生成された応答本文を表示します。
print(resp.choices[0].message.content)
