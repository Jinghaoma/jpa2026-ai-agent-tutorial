"""
V8：スキルによるWeb検索

概要：
必要なときだけSKILL.mdを読み、通常のコマンドとしてWeb検索手順を実行するエージェントです。

前バージョンから追加・変更した要素：
・V7の専用「検索:」分岐を使わず、brave-searchスキルを読んで検索方法を学ぶ方式へ変更しました。
・スキルの概要とSKILL.mdの場所をsystem promptに追加しました。
"""

from openrouter import OpenRouter
import subprocess

# OpenRouter公式SDKのクライアントを作成します。
client = OpenRouter(
    api_key="ここをAPI-Keyに書き換えてください",
)

# 利用可能なスキルと、その読み方をsystem promptで指定します。
# r付き文字列で、Windowsパスのバックスラッシュをそのまま保持します。
messages = [
    {
        "role": "system",
        "content": r"""
あなたの目標は、ユーザーから与えられたタスクを、実際にコンピュータを操作して完了することです。

あなたは必要に応じてコマンドを実行できます。
あなたが出力したコマンドは、Pythonの以下の処理によって実行されます。

subprocess.run(command, shell=True, check=True)

実行環境はWindowsです。基本的にWindows CMDで実行可能なコマンドを使用してください。
コマンドの作業フォルダはプロジェクトのルートです。

利用可能なスキルがあります。

・brave-search: 最新情報や外部情報をWeb検索する。
  説明ファイル: code\skills\brave-search\SKILL.md

スキルが必要な場合は、説明ファイルをまだ読んでいなければ、最初にコマンドで読み取ってください。
その後、説明ファイルに書かれた手順に従ってください。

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

    # モデルは必要に応じてSKILL.mdを読み、コマンドとして手順を実行します。
    while True:
        resp = client.chat.send(
            model="deepseek/deepseek-v4-flash-0731",
            messages=messages,
        )
        answer = resp.choices[0].message.content
        print(f"\nAI：{answer}")
        messages.append({"role": "assistant","content": answer})
        # スキルの読み取りもWeb検索も通常のコマンドとして実行します。
        if answer.startswith("コマンド:"):
            command = answer.replace("コマンド:", "", 1).strip()
            try:
                result = subprocess.run(
                    command,
                    shell=True,check=True,
                    capture_output=True,text=True
                )
                output = result.stdout
            except subprocess.CalledProcessError as e:
                output = e.stderr
            print(f"\n実行結果：{output}")
            # コマンド出力をモデルへ返し、次の判断材料にします。
            messages.append({
                "role": "user",
                "content": f"コマンドの実行結果：\n{output}"
            })
        # タスクが完了した場合
        # 「完了:」なら現在のタスクを終了します。
        elif answer.startswith("完了:"):
            break
