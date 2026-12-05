import json

import httpx

from services.knowledge.collection import collect, store_cards


def test_collection_uses_only_m5_and_deduplicates(tmp_path):
    seen = []

    def transport(request):
        target = json.loads(request.content)["url"]
        seen.append(target)
        if "stackexchange" in target:
            return httpx.Response(200, json={"status_code": 200, "body": json.dumps({
                "items": [{"question_id": 456, "title": "A technical source",
                           "body_markdown": "Pharmacy inventory tracking software helps reduce stockouts and improve patient service.",
                           "link": "https://stackoverflow.com/questions/456/source"}]
            })})
        return httpx.Response(200, json={"status_code": 200, "body": json.dumps({
            "hits": [{"objectID": "123", "title": "A source title", "story_text": "Original source text"}]
        })})

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards, queries = collect("inventory tracking for pharmacies", client, "http://m5-tool-layer:8004")
    assert seen and all(item.startswith("https://") for item in seen)
    assert queries
    assert {card.source for card in cards} == {"hackernews", "stackoverflow"}
    assert any(card.url == "https://news.ycombinator.com/item?id=123" and
               card.text == "Original source text" for card in cards)
    assert any(card.url.endswith("/456/source") for card in cards)
    path = str(tmp_path / "index.sqlite3")
    assert store_cards(path, cards) == 2
    assert store_cards(path, cards) == 0
