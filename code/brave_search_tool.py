import json
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

sys.stdout.reconfigure(encoding="utf-8")

def search(query):
    key_file = Path(__file__).resolve().parent.parent / "Brave Search API.txt"
    api_key = key_file.read_text(encoding="utf-8-sig").strip()

    params = urlencode({"q": query, "count": 5})
    request = Request(
        f"https://api.search.brave.com/res/v1/web/search?{params}",
        headers={
            "Accept": "application/json",
            "X-Subscription-Token": api_key,
        },
    )

    with urlopen(request, timeout=30) as response:
        data = json.load(response)

    results = data.get("web", {}).get("results", [])
    if not results:
        return "検索結果はありませんでした。"

    return "\n\n".join(
        f"{i}. {item['title']}\n{item['url']}\n{item.get('description', '')}"
        for i, item in enumerate(results, 1)
    )


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or input("検索語：")
    try:
        print(search(query))
    except Exception as e:
        print(f"検索エラー：{e}")
