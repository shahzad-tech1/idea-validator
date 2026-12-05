import json

import httpx

from services.knowledge.collection import collect, store_cards


def test_collection_uses_only_m5_and_deduplicates(tmp_path):
    seen = []

    def transport(request):
        seen.append(str(request.url))
        return httpx.Response(200, json={"status_code": 200, "body": json.dumps({
            "hits": [{"objectID": "123", "title": "A source title", "story_text": "Original source text"}]
        })})

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards, queries = collect("inventory tracking for pharmacies", client, "http://m5-tool-layer:8004")
    assert seen and set(seen) == {"http://m5-tool-layer:8004/fetch"}
    assert queries
    assert cards[0].url == "https://news.ycombinator.com/item?id=123"
    assert cards[0].text == "Original source text"
    path = str(tmp_path / "index.sqlite3")
    assert store_cards(path, cards) == 1
    assert store_cards(path, cards) == 0
