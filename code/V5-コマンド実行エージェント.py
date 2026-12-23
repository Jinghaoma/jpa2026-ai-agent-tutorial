"""
V5：コマンド実行エージェント

概要：
LLMが出力したWindowsコマンドをPythonが実行し、結果をモデルへ返します。

前バージョンから追加・変更した要素：
・V4の固定コマンドを、LLMがタスクに応じて生成する方式へ変更しました。
・「コマンド:」と「完了:」の出力形式をsystem promptで定義しました。
・コマンドの実行結果を会話履歴へ戻すエージェントループを追加しました。
"""

from openrouter import OpenRouter
import subprocess

# OpenRouter公式SDKのクライアントを作成します。
client = OpenRouter(
    api_key="ここをAPI-Keyに書き換えてください",
)

# エージェントが使用できる出力形式をsystem promptで指定します。
messages = [
    {
        "role": "system",
        "content": """
あなたの目標は、ユーザーから与えられたタスクを、実際にコンピュータを操作して完了することです。

あなたは必要に応じてコマンドを実行できます。
あなたが出力したコマンドは、Pythonの以下の処理によって実行されます。

subprocess.run(command, shell=True, check=True)

実行環境はWindowsです。基本的にWindows CMDで実行可能なコマンドを使用してください。

各回答では、必ず以下のどちらか一方の形式だけを使用してください。

1. コマンドの実行が必要な場合

コマンド: XXX

XXXには実行するコマンドそのものだけを書いてください。
説明、Markdown、コードブロック、その他の文章は付けないでください。

2. タスクの完了を確認できた場合

完了: XXX

XXXには、実際に確認できた結果に基づいて、
ユーザーに返す最終的な回答または要約を書いてください。

"""
    }
]

# 外側のループはユーザーから新しいタスクを受け取ります。
while True:
    user_input = input("\nあなた：")
    messages.append({"role": "user","content": user_input})

    # 内側のループはタスクが完了するまでモデルと実行結果を往復します。
    while True:
        resp = client.chat.send(
            model="deepseek/deepseek-v4-flash-0731",
            messages=messages,
        )
        answer = resp.choices[0].message.content
        print(f"\nAI：{answer}")
        messages.append({"role": "assistant","content": answer})
        # 「コマンド:」なら、接頭辞を外してWindows上で実行します。
        if answer.startswith("コマンド:"):
            command = answer.replace("コマンド:", "", 1).strip()
            try:
                result = subprocess.run(
                    command,
                    shell=True,check=True,
                    capture_output=True,text=True,
                )
                output = result.stdout
            except subprocess.CalledProcessError as e:
                output = e.stderr
            print(f"\n実行結果：{output}")
            # 実行結果をモデルへ返し、次の判断材料にします。
            messages.append({
                "role": "user",
                "content": f"コマンドの実行結果：\n{output}"
            })
        # タスクが完了した場合
        # 「完了:」なら現在のタスクを終了します。
        elif answer.startswith("完了:"):
            break
