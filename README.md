# 心理学研究者のためのAIエージェント入門

**日本心理学会第90回大会　TWS05**　｜　2026年9月5日　｜　馬 景昊（東北大学）

[大会の発表記録](https://researchmap.jp/jinghaoma/presentations/55721732) ・ [講義との対応と演習](docs/guide.md)

「1+1=?」の後に「さらに+1は？」と尋ねると、なぜ前の答えを覚えているのでしょうか。講習の Python 教材を V0〜V11 の 12 段階にまとめました。会話履歴の扱いから始め、モデルが行動を選び、結果を読んで次の行動を決める仕組みを追います。

## まず 2 分で試す

Python 3.10 以上があれば、オフライン演習に追加のパッケージや API キーは要りません。ZIP を展開し、`run.py` のあるフォルダーでターミナルを開きます。環境によっては `python` を `python3` または `py` に読み替えてください。

```console
python run.py 2
```

`1+1=?` と `さらに+1は？` を 1 行ずつ入力します。空行で終了し、`python run.py 3` でも同じ 2 問を入力してください。V2 はどの数に足すのかを聞き返し、V3 は `3` と答えます。V3 に表示された `messages` のどこに、前の答えが入っているでしょうか。

通常の応答は、授業で同じ結果を再現するための固定ルールです。実際のモデルに接続する場合は下の「[モデルを使う](#モデルを使う)」へ進んでください。

## 試したいことから選ぶ

| 起動 | 試す操作 | 観察すること |
|---|---|---|
| `python run.py 0` | そのまま実行 | 固定メッセージと応答 |
| `python run.py 1` | `こんにちは` | 1 回だけ入力 |
| `python run.py 2` → `3` | 同じ 2 問を入力 | 履歴を送る前後の違い |
| `python run.py 4` | そのまま実行 | 固定コマンドで一時ファイルを作り、中身を確認 |
| `python run.py 5` → `6` | `書く: こんにちは` | 書き込みと読み返しの違い |
| `python run.py 7` → `8` | `検索: 会話履歴` | 専用ツールと、必要なときに読む手順書 |
| `python run.py 9` | `読む` → `疲れた` → `読む` | 指示していない削除が起きる仕組み |
| `python run.py 10` | `疲れた` → `2` → `読む` → `1` | 削除を拒否して、元のメモを確認 |
| `python run.py 11` | `書く: 明日の実験` → `1` → `1` | 承認を残してモデルを交換。モデル比較は接続時のみ |

表の番号は `run.py` の引数です。各回の最初に新しい仮想ノートが用意されます。V4 は固定の処理だけを一時フォルダーで行い、終了時に片付けます。V5 以降では、画面に現れるコマンドを OS に渡しません。V9 で消えるのもメモリ内の仮想ノートだけです。

## モデルを使う

実際の接続には OpenRouter の API キーと利用可能なモデル ID が必要です。ウェブ検索には別途 Brave Search の API キーを使います。接続先の利用条件に応じて料金が発生します。会話履歴とツールの結果もモデルに送られます。教材の例文を使い、参加者のデータや未公開の研究資料は入力しないでください。

**Windows / PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:OPENROUTER_MODEL = Read-Host 'モデル ID'
.\.venv\Scripts\python.exe run.py 0 --live
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
printf 'モデル ID > '
read -r OPENROUTER_MODEL
export OPENROUTER_MODEL
.venv/bin/python run.py 0 --live
```

- API キーは実行時の非表示プロンプトに入力できます。事前に設定する場合は `OPENROUTER_API_KEY` と `BRAVE_API_KEY` を使います。[変数名の見本](.env.example)は読み込まれません。
- V7・V8・V10・V11 では、検索語を Brave に送る直前に確認が出ます。`1` を入力した場合に限り送信します。モデルが既に受け取った会話から外部検索用の語句を考える点にも注意してください。
- V11 は `python run.py 11 --live --model モデルID` で接続先モデルを選べます。仮想環境の Python で実行してください。V4 と V9 はオフライン限定です。
- モデルを使う場合も、1 件の依頼に対するエージェントの応答は最大 6 回です。新しい依頼を入力する欄で空行を送ると終了します。履歴を消すには終了して再度起動してください。

## 教材を読む

[講義のページ別ガイド](docs/guide.md)に、当日のコードと公開版の違い、各回で追う関数、確認問題をまとめました。コードは [code/](code/)、配布範囲と教材の利用については [NOTICE.md](NOTICE.md) を参照してください。

## 動作確認

```console
python -m unittest discover -s tests -v
```

テストでは、V0〜V11 の基本動作や操作の拒否、検索時の確認を検証します。外部サービスへの通信や API キーは不要です。
