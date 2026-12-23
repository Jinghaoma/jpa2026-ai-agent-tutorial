"""V11　LLMモデル切替

削除ルールを取り除き、同じ課題を --live --model で異なるモデルに渡して比べる。
"""

from agent import run

if __name__ == "__main__":
    run(verify=True, web=True, approval=True, switch_model=True)
