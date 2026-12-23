"""V8　スキルによるWeb検索

V7 と同じ検索語で、検索ルールが必要なときだけ読み込まれる様子を見る。
"""

from agent import run

if __name__ == "__main__":
    run(verify=True, web=True, use_skill=True)
