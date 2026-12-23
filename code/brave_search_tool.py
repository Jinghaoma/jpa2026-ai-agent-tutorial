"""検索語を確認した後にだけ使う、Brave Search の読み取り専用ツール。"""

from http.client import HTTPSConnection
from json import loads
from urllib.parse import urlencode

from workshop import key, visible


def search(query):
    if not query or len(query) > 180 or query != visible(query) or "\n" in query:
        raise ValueError("検索語は 1〜180 文字の 1 行で指定してください。")
    secret = key("BRAVE_API_KEY")
    params = urlencode({"q": query, "count": 5})
    connection = HTTPSConnection("api.search.brave.com", timeout=15)
    try:
        connection.request("GET", "/res/v1/web/search?" + params,
                           headers={"Accept": "application/json", "X-Subscription-Token": secret})
        response = connection.getresponse()
        if response.status != 200:
            raise RuntimeError("検索サービスからの応答を確認してください。")
        data = loads(response.read(1_000_000))
    finally:
        connection.close()
    rows = data.get("web", {}).get("results", [])[:5]
    return "\n\n".join(
        f"{i}. {visible(item.get('title', ''))[:150]}\n{visible(item.get('url', ''))[:300]}\n"
        f"{visible(item.get('description', ''))[:300]}" for i, item in enumerate(rows, 1)
    ) or "検索結果はありませんでした。"
