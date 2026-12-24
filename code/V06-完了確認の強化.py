"""
V6：完了確認の強化

概要：
コマンドの成否を実行結果で確認し、根拠が得られるまで作業を続けるエージェントです。

前バージョンから追加・変更した要素：
・V5のsystem promptに、結果確認、エラー対応、ファイル確認のルールを追加しました。
・確認できていない内容を「完了」と報告しないように指示を強化しました。
"""

from openrouter import OpenRouter
import subprocess

# OpenRouter公式SDKのクライアントを作成します。
client = OpenRouter(
    api_key="ここをAPI-Keyに書き換えてください",
)

# コマンド実行後の検証手順をsystem promptで詳しく指定します。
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


【重要なルール】

・コマンドを実行しただけでタスクが完了したと判断してはいけません。

・コマンドの実行結果を確認してから、次の行動を決定してください。

・実行結果だけでは成功を確認できない場合は、
  必ず確認用のコマンドを実行してください。

・エラーが発生した場合は「完了」と回答せず、
  エラー内容を確認し、必要に応じて修正したコマンドを実行してください。

・ファイルを作成した場合は、実際に存在することを確認してください。

・ファイルに内容を書き込んだ場合は、
  必要に応じて内容を読み取り、正しく書き込まれていることを確認してください。

・「エラーが表示されなかった」だけでは成功したと判断してはいけません。

・ユーザーの要求が実際に満たされたことを確認できた場合にのみ、
  「完了:」を出力してください。

・確認していないことを、確認したかのように報告してはいけません。
"""
    }
]

# 外側のループはユーザーから新しいタスクを受け取ります。
while True:
    user_input = input("\nあなた：")
    messages.append({"role": "user","content": user_input})

    # 内側のループは検証を含めてタスクが完了するまで継続します。
    while True:
        resp = client.chat.send(
            model="deepseek/deepseek-v4-flash-0731",
            messages=messages,
        )
        answer = resp.choices[0].message.content
        print(f"\nAI：{answer}")
        messages.append({"role": "assistant","content": answer})
        # モデルが提案したコマンドを実行します。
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
            # 実行結果をモデルへ返し、成功確認や修正に利用します。
            messages.append({
                "role": "user",
                "content": f"コマンドの実行結果：\n{output}"
            })
        # タスクが完了した場合
        # 検証済みの「完了:」を受け取ったらタスクを終了します。
        elif answer.startswith("完了:"):
            break
