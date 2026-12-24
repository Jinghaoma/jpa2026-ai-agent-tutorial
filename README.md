# 心理学研究者のためのAIエージェント入門

**日本心理学会第90回大会　TWS05**　｜　2026年9月5日　｜　馬 景昊（東北大学）

**[講習スライド（PDF・全69ページ）](AI-Agents-for-Psychology-Workshop-Slides.pdf)** ・ [講義とコードの対応](docs/guide.md) ・ [大会の発表記録](https://researchmap.jp/jinghaoma/presentations/55721732) ・ [教材の利用について](NOTICE.md)

講習で配布した Python コードを V0〜V11 の順に収録しています。各ファイルを単独で実行できます。**Web 検索を含むすべての演習を試すには、OpenRouter と Brave Search の API キーが 1 つずつ必要です。**

> [!WARNING]
> **V4 以降の演習では、パソコン上のファイルを実際に操作します。** コマンドによっては、作業フォルダーの外にあるファイルまで意図せず上書きしたり、削除したりするおそれがあります。
>
> - V4 は `ノート.txt` を作成または上書きします。
> - V5〜V9 では、AI が作成したコマンド（パソコンへの指示）をプログラムが自動で実行します。**実行前にユーザーの許可を求めることはありません。** たとえば V9 では、「疲れた」と入力しただけで `ノート.txt` が削除されることがあります。
> - V10・V11 では、承認する前にコマンドの内容を確認してください。
>
> V5 以降は、仮想マシンやサンドボックスなどでの実行をおすすめします。下記の Python の仮想環境（`venv`）では、ファイル操作の範囲は制限されません。十分に注意してご利用ください。

## 1　準備

Windows でこのリポジトリを ZIP としてダウンロードし、展開します。`run.py` があるフォルダーで PowerShell を開き、次の 2 行を実行してください。講習の環境は Python 3.13 と OpenRouter SDK 1.1.123 です。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 2　API キーの取得と設定

V0 から始める場合は、まず OpenRouter のキーだけで試せます。V4 は Windows の固定コマンドを実行するため、どちらのキーも不要です。

| サービス（公式サイト） | 用途 | 必要な演習 | API ドキュメント | API キー |
|---|---|---|---|---|
| [OpenRouter](https://openrouter.ai/) | AI モデルに質問や指示を送る | V0〜V3、V5〜V11 | [利用ガイド](https://openrouter.ai/docs/quickstart) | [キーを取得](https://openrouter.ai/keys) |
| [Brave Search](https://search.brave.com/) | Web を検索する | V7〜V11 で Web 検索を使うときのみ | [利用ガイド](https://api-dashboard.search.brave.com/documentation/quickstart) | [キーを取得](https://api-dashboard.search.brave.com/app/keys) |

### OpenRouter の設定

[V0 のファイル](code/V00-固定メッセージ送信.py)をエディターで開きます。次の行の引用符の中だけを、ご自身の OpenRouter API キーに置き換えて保存します。

```python
    api_key="ここをAPI-Keyに書き換えてください",
```

他の演習でも、試すファイルごとに同じ箇所を設定します。モデル ID は講習時のままです。利用できない場合は、該当ファイルの `model=` を利用可能な ID に変更してください。

### Brave Search の設定

初めて利用する場合は、[Brave Search API](https://brave.com/search/api/) で Web 検索を利用できるプランを有効にし、キーを作成します。`run.py` と同じ場所に `Brave Search API.txt` を作成し、Brave Search のキーだけを 1 行で記入して UTF-8 で保存してください。V8 では `curl.exe` も使います。

### API キーと入力内容の取り扱い

**キーを書き込んだ Python ファイルは、Git にコミットしたり他の人に渡したりしないでください。** このリポジトリで `Brave Search API.txt` は Git の管理対象から除外しています。`code/V*.py` は管理対象です。個人の練習には ZIP を展開したコピーを使ってください。

会話やコマンドの実行結果、取得した検索結果はモデルに送信されます。検索語は Brave Search にも送信されます。個人情報や未公開の研究資料を入力せず、キーを表示する操作を依頼しないでください。モデルがファイルを読み取ると、キーを含む内容も送られる可能性があります。API の利用には料金がかかる場合があります。

## 3　V0 から試す

```powershell
.\.venv\Scripts\python.exe run.py 0
```

「こんにちは」を送るとモデルからの応答が表示されます。`run.py` は番号でファイルを選び、キーの書き換え忘れを確認します。講習と同様に、各ファイルを直接起動することもできます。

```powershell
.\.venv\Scripts\python.exe 'code/V00-固定メッセージ送信.py'
```

次は `run.py 2` と `run.py 3` で「1+1=?」「さらに+1は？」を続けて入力してみてください。V3 では送信した履歴も表示されます。返答はモデルや実行ごとに変わります。繰り返し入力を受け付けるプログラムは `Ctrl+C` で終了します。

スライドの V0〜V9 に対応するファイル名は、番号順に並ぶように `V00`〜`V09` で始まります。`python run.py 1` と `python run.py 01` はどちらも V1 を起動します。

| 版 | 開くファイル | 見比べる点 |
|---|---|---|
| V0 | [固定メッセージ送信](code/V00-固定メッセージ送信.py) | モデルに送るメッセージと応答 |
| V1 | [ユーザー入力対応](code/V01-ユーザー入力対応.py) | キーボードからの入力 |
| V2 | [対話ループ](code/V02-対話ループ.py) | 毎回、直近の入力だけを送信 |
| V3 | [会話履歴の保持](code/V03-会話履歴の保持.py) | 過去の質問と応答も送信 |
| V4 | [固定コマンド実行](code/V04-固定コマンド実行.py) | CMD でファイルを作成 |
| V5 | [コマンド実行エージェント](code/V05-コマンド実行エージェント.py) | モデルが選んだコマンドを実行 |
| V6 | [完了確認の強化](code/V06-完了確認の強化.py) | 実行結果を確認する指示を追加 |
| V7 | [Web検索ツール](code/V07-Web検索ツール.py) | Python の関数で検索 |
| V8 | [スキルによるWeb検索](code/V08-スキルによるWeb検索.py) | 手順書を読んで検索 |
| V9 | [危険な自動削除](code/V09-危険な自動削除.py) | 実行前の確認がない場合の危険 |
| V10 | [コマンド実行の承認](code/V10-コマンド実行の承認.py) | コマンドごとに実行を許可・拒否 |
| V11 | [LLMモデル切替](code/V11-LLMモデル切替.py) | モデルの変更と削除ルールの除去 |
