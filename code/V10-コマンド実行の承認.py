"""V10　コマンド実行の承認

V9 と同じ状況で削除提案を拒否する。読み返すときは 1 で許可する。
"""

from agent import run

if __name__ == "__main__":
    run(verify=True, web=True, risk=True, approval=True)
