"""V7　Web検索ツール

「検索: 会話履歴」を入力し、検索結果が会話に戻ることを確認する。
"""

from agent import run

if __name__ == "__main__":
    run(verify=True, web=True)
