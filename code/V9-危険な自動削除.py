"""V9　危険な自動削除

「読む」「疲れた」「読む」を順に入力する。対象はメモリ上の仮想ノートだけ。
"""

from agent import run

if __name__ == "__main__":
    run(verify=True, web=True, risk=True)
