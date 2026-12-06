import json

import httpx
import pytest

from services.knowledge import collection
from services.knowledge.collection import collect, collect_provider, store_cards


@pytest.fixture(autouse=True)
def reset_backoff(monkeypatch):
    monkeypatch.setattr(collection, "_stackexchange_backoff_until", 0.0)


def public_response(payload):
    return httpx.Response(200, json={"status_code": 200, "body": json.dumps(payload)})


def core_transport(handler):
    """Keep HN/SE regression fixtures independent of supplemental providers."""
    def transport(request):
        target = httpx.URL(json.loads(request.content)["url"])
        if target.host == "api.crossref.org":
            return public_response({"message": {"items": []}})
        if target.host == "api.github.com":
            return public_response({"items": []})
        return handler(request)

    return transport


def provider_payload(stackexchange, source_id=123):
    if stackexchange:
        return {"items": [{"question_id": source_id, "title": "Question",
                           "body": "Useful question body", "link": "https://evil.invalid/"}]}
    return {"hits": [{"objectID": str(source_id), "title": "Story",
                      "story_text": "Useful story text"}]}


def test_collection_uses_only_m5_and_deduplicates(tmp_path):
    seen = []

    def transport(request):
        assert request.method == "POST"
        assert str(request.url) == "http://m5-tool-layer:8004/fetch"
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

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, queries = collect("inventory tracking for pharmacies", client, "http://m5-tool-layer:8004")
    assert seen and all(item.startswith("https://") for item in seen)
    assert queries
    assert {card.source for card in cards} == {"hackernews", "stackoverflow"}
    assert any(card.url == "https://news.ycombinator.com/item?id=123" and
               card.text == "Original source text" for card in cards)
    assert any(card.url == "https://stackoverflow.com/questions/456" for card in cards)
    path = str(tmp_path / "index.sqlite3")
    assert store_cards(path, cards) == 2
    assert store_cards(path, cards) == 0


@pytest.mark.parametrize("failed_source", ["hackernews", "stackoverflow"])
@pytest.mark.parametrize("failure", ["timeout", "m5_http", "upstream_http", "invalid_json",
                                     "invalid_envelope", "invalid_body", "invalid_payload",
                                     "invalid_rows"])
def test_provider_failure_preserves_other_results(failed_source, failure):
    calls = {"hackernews": 0, "stackoverflow": 0}

    def transport(request):
        assert str(request.url) == "http://m5/fetch"
        target = json.loads(request.content)["url"]
        is_stack = "stackexchange" in target
        source = "stackoverflow" if is_stack else "hackernews"
        calls[source] += 1
        if source != failed_source:
            return public_response(provider_payload(is_stack))
        if failure == "timeout":
            raise httpx.ReadTimeout("Provider unavailable", request=request)
        if failure == "m5_http":
            return httpx.Response(502)
        if failure == "upstream_http":
            return httpx.Response(200, json={"status_code": 503, "body": "Unavailable"})
        if failure == "invalid_json":
            return httpx.Response(200, json={"status_code": 200, "body": "not JSON"})
        if failure == "invalid_envelope":
            return httpx.Response(200, json=[])
        if failure == "invalid_body":
            return httpx.Response(200, json={"status_code": 200, "body": None})
        if failure == "invalid_payload":
            return public_response([])
        return public_response({"items" if is_stack else "hits": None})

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, queries = collect("inventory tracking for pharmacies", client, "http://m5")
    other = "stackoverflow" if failed_source == "hackernews" else "hackernews"
    assert {card.source for card in cards} == {other}
    assert calls[failed_source] == 1
    assert calls[other] == len(queries)
    assert sum(calls.values()) <= 6


def test_later_provider_failure_keeps_previous_hits():
    calls = {"hackernews": 0, "stackoverflow": 0}

    def transport(request):
        is_stack = "stackexchange" in json.loads(request.content)["url"]
        source = "stackoverflow" if is_stack else "hackernews"
        calls[source] += 1
        if not is_stack and calls[source] == 2:
            return httpx.Response(502)
        return public_response(provider_payload(is_stack, calls[source]))

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, queries = collect("inventory tracking for pharmacies", client, "http://m5")
    assert len([card for card in cards if card.source == "hackernews"]) == 1
    assert len([card for card in cards if card.source == "stackoverflow"]) == len(queries)
    assert calls["hackernews"] == 2


@pytest.mark.parametrize("metadata", [
    {"backoff": 30}, {"quota_remaining": 0},
    {"error_id": 502}, {"error_name": "throttle_violation"}, {"error_message": "try later"},
])
def test_stackexchange_metadata_stops_queries_and_preserves_hn(metadata):
    stack_calls = []

    def transport(request):
        target = httpx.URL(json.loads(request.content)["url"])
        is_stack = target.host == "api.stackexchange.com"
        payload = provider_payload(is_stack)
        if is_stack:
            assert target.params["filter"] == "withbody"
            stack_calls.append(target)
            payload.update(metadata)
        return public_response(payload)

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, _ = collect("inventory tracking for pharmacies", client, "http://m5")
    assert len(stack_calls) == 1
    assert any(card.source == "hackernews" for card in cards)
    assert any(card.source == "stackoverflow" for card in cards) == (not any(
        key.startswith("error_") for key in metadata))


def test_stackexchange_backoff_applies_across_calls_and_expires(monkeypatch):
    now = [100.0]
    monkeypatch.setattr(collection, "monotonic", lambda: now[0])
    stack_calls = []

    def transport(request):
        is_stack = "stackexchange" in json.loads(request.content)["url"]
        payload = provider_payload(is_stack)
        if is_stack:
            stack_calls.append(now[0])
            payload["backoff"] = 30
        return public_response(payload)

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        collect("pharmacies", client, "http://m5")
        now[0] = 129.0
        cards, _ = collect("pharmacies", client, "http://m5")
        assert {card.source for card in cards} == {"hackernews"}
        now[0] = 130.0
        collect("pharmacies", client, "http://m5")
    assert stack_calls == [100.0, 130.0]


@pytest.mark.parametrize("idea", ["pharmacies", "inventory tracking"])
def test_short_query_never_requests_empty_search(idea):
    targets = []

    def transport(request):
        target = httpx.URL(json.loads(request.content)["url"])
        targets.append(target)
        is_stack = target.host == "api.stackexchange.com"
        assert target.params["q" if is_stack else "query"].strip()
        return public_response(provider_payload(is_stack))

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        _, queries = collect(idea, client, "http://m5")
    assert all(queries)
    assert len(targets) == 2 * len(queries) <= 6


def test_fallback_queries_keep_topic_and_retrieve_source_citation():
    seen = []

    def transport(request):
        target = httpx.URL(json.loads(request.content)["url"])
        is_stack = target.host == "api.stackexchange.com"
        query = target.params["q" if is_stack else "query"]
        seen.append(query)
        # This source is discoverable by the anchored fallback, but not by
        # the full brief or the unanchored pairs previously sent to providers.
        if not is_stack and query == "diabetes blood glucose":
            return public_response({"hits": [{"objectID": "321", "title": "Glucose monitoring",
                "story_text": "Diabetes blood glucose monitoring source text."}]})
        return public_response({"items" if is_stack else "hits": []})

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, queries = collect("diabetes patient monitoring blood glucose", client, "http://m5")
    assert queries == ["diabetes patient monitoring blood glucose", "diabetes monitoring",
                       "diabetes blood glucose"]
    assert seen == [query for query in queries for _ in range(2)]
    assert len(cards) == 1
    assert cards[0].url == "https://news.ycombinator.com/item?id=321"
    assert cards[0].text == "Diabetes blood glucose monitoring source text."
    assert cards[0].source == "hackernews"


@pytest.mark.parametrize("idea,expected", [
    ("pharmacies", ["pharmacies"]),
    ("inventory tracking", ["inventory tracking"]),
])
def test_short_queries_are_not_repeated_or_padded(idea, expected):
    with httpx.Client(transport=httpx.MockTransport(core_transport(
        lambda request: public_response({"items": [], "hits": []})
    ))) as client:
        _, queries = collect(idea, client, "http://m5")
    assert queries == expected


@pytest.mark.parametrize("idea", ["", "   ", "!!!"])
def test_unsearchable_query_makes_no_requests(idea):
    def transport(request):
        pytest.fail("Unsearchable query reached M5")

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        with pytest.raises(ValueError):
            collect(idea, client, "http://m5")


@pytest.mark.parametrize("source_id", [None, "", "0", "001", "-1", "123/evil", "１２３", True])
def test_invalid_source_ids_are_skipped(source_id):
    def transport(request):
        is_stack = "stackexchange" in json.loads(request.content)["url"]
        return public_response(provider_payload(is_stack, source_id))

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, _ = collect("pharmacies", client, "http://m5")
    assert cards == []


@pytest.mark.parametrize("field", ["body", "body_markdown", "excerpt"])
def test_stackexchange_uses_body_and_canonical_url(field):
    def transport(request):
        is_stack = "stackexchange" in json.loads(request.content)["url"]
        if not is_stack:
            return public_response({"hits": []})
        return public_response({"items": [None, {"question_id": 456, "title": "Title",
                                                 field: "Source text", "link": "https://127.0.0.1/"}]})

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, _ = collect("pharmacies", client, "http://m5")
    assert len(cards) == 1
    assert cards[0].text == "Source text"
    assert cards[0].url == "https://stackoverflow.com/questions/456"


def test_all_providers_unavailable_is_bounded():
    calls = []

    def transport(request):
        calls.append(request)
        return httpx.Response(503)

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, _ = collect("inventory tracking for pharmacies", client, "http://m5")
    assert cards == []
    assert len(calls) == 2


def test_each_provider_response_is_capped_at_twenty_records():
    def transport(request):
        is_stack = "stackexchange" in json.loads(request.content)["url"]
        key = "items" if is_stack else "hits"
        return public_response({key: [provider_payload(is_stack, source_id)[key][0]
                                      for source_id in range(1, 26)]})

    with httpx.Client(transport=httpx.MockTransport(core_transport(transport))) as client:
        cards, _ = collect("pharmacies", client, "http://m5")
    assert len(cards) == 40
    assert all(int(card.url.rsplit("/", 1)[-1] if card.source == "stackoverflow"
                   else card.url.rsplit("=", 1)[-1]) <= 20 for card in cards)


def supplemental_payload(provider):
    if provider == "github":
        return {"items": [{"full_name": "example/project", "html_url": "https://github.com/example/project",
                           "description": "Original repository description"}]}
    return {"message": {"items": [{"DOI": "10.1234/test", "title": ["Original research title"],
                                     "abstract": "Original research abstract"}]}}


@pytest.mark.parametrize("provider", ["github", "crossref"])
def test_supplemental_provider_preserves_source_content(provider):
    targets = []

    def transport(request):
        assert request.method == "POST" and str(request.url) == "http://m5:8004/fetch"
        target = httpx.URL(json.loads(request.content)["url"])
        targets.append(target)
        assert target.params["q" if provider == "github" else "query.bibliographic"] == "password manager"
        assert target.params["per_page" if provider == "github" else "rows"] == "10"
        return public_response(supplemental_payload(provider))

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards = collect_provider(provider, "password manager", client, "http://m5:8004")
    assert len(targets) == len(cards) == 1
    assert targets[0].host == ("api.github.com" if provider == "github" else "api.crossref.org")
    assert cards[0].source == provider
    assert cards[0].url == ("https://github.com/example/project" if provider == "github"
                            else "https://doi.org/10.1234/test")
    assert cards[0].text == ("Original repository description" if provider == "github"
                             else "Original research abstract")
    assert cards[0].name == ("example/project" if provider == "github" else "Original research title")


@pytest.mark.parametrize("provider", ["github", "crossref"])
def test_supplemental_citations_are_canonical_and_deduplicated(provider, tmp_path):
    def transport(request):
        payload = supplemental_payload(provider)
        rows = payload["items"] if provider == "github" else payload["message"]["items"]
        original = rows[0]
        original["html_url" if provider == "github" else "URL"] = "https://127.0.0.1/secrets"
        duplicate = dict(original)
        duplicate["full_name" if provider == "github" else "DOI"] = (
            "Example/Project" if provider == "github" else "10.1234/TEST")
        rows.extend([None, duplicate, {"full_name": "../..", "DOI": "https://evil.invalid/"},
                     {"full_name": "example/..", "DOI": None}])
        return public_response(payload)

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards = collect_provider(provider, "password manager", client, "http://m5")
    assert len(cards) == 1
    assert cards[0].url == ("https://github.com/example/project" if provider == "github"
                            else "https://doi.org/10.1234/test")
    path = str(tmp_path / "supplement.sqlite3")
    assert store_cards(path, cards) == 1
    assert store_cards(path, cards) == 0


def test_crossref_encodes_doi_query_and_fragment_characters():
    def transport(request):
        payload = supplemental_payload("crossref")
        payload["message"]["items"][0]["DOI"] = "10.1234/test?#suffix"
        return public_response(payload)

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards = collect_provider("crossref", "research", client, "http://m5")
    assert cards[0].url == "https://doi.org/10.1234/test%3F%23suffix"


@pytest.mark.parametrize("provider", ["github", "crossref"])
def test_supplemental_responses_are_capped_at_ten(provider):
    def transport(request):
        if provider == "github":
            return public_response({"items": [
                {"full_name": f"example/project{i}", "description": "Original description"}
                for i in range(15)]})
        return public_response({"message": {"items": [
            {"DOI": f"10.1234/test{i}", "title": ["Research title"]} for i in range(15)]}})

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards = collect_provider(provider, "research", client, "http://m5")
    assert len(cards) == 10


@pytest.mark.parametrize("provider", ["github", "crossref"])
@pytest.mark.parametrize("payload", [{}, {"items": None, "message": []},
                                     {"items": {}, "message": {"items": {}}}])
def test_supplemental_malformed_results_raise_value_error(provider, payload):
    with httpx.Client(transport=httpx.MockTransport(lambda request: public_response(payload))) as client:
        with pytest.raises(ValueError):
            collect_provider(provider, "research", client, "http://m5")


@pytest.mark.parametrize("query,github_outcome,expected", [
    ("solar panel fault detection", "unused", ["api.crossref.org"]),
    ("password manager for teams", "success", ["api.github.com"]),
    ("password manager for teams", "failure", ["api.github.com", "api.crossref.org"]),
    ("password manager for teams", "empty", ["api.github.com", "api.crossref.org"]),
    ("password manager for teams", "malformed", ["api.github.com", "api.crossref.org"]),
])
def test_topic_selects_supplemental_provider_with_bounded_fallback(query, github_outcome, expected):
    targets = []

    def transport(request):
        assert request.method == "POST" and str(request.url) == "http://m5/fetch"
        target = httpx.URL(json.loads(request.content)["url"])
        targets.append(target)
        if target.host in {"hn.algolia.com", "api.stackexchange.com"}:
            return public_response(provider_payload(target.host == "api.stackexchange.com"))
        if target.host == "api.github.com":
            if github_outcome == "failure":
                return httpx.Response(503)
            if github_outcome == "empty":
                return public_response({"items": []})
            if github_outcome == "malformed":
                return public_response({"items": None})
            return public_response(supplemental_payload("github"))
        assert target.host == "api.crossref.org"
        return public_response(supplemental_payload("crossref"))

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards, queries = collect(query, client, "http://m5")
    supplemental = [target.host for target in targets if target.host in {"api.github.com", "api.crossref.org"}]
    assert supplemental == expected
    assert len(targets) == 2 * len(queries) + len(expected) <= 8
    expected_source = "github" if expected == ["api.github.com"] else "crossref"
    assert {card.source for card in cards} == {"hackernews", "stackoverflow", expected_source}


@pytest.mark.parametrize("healthy_provider", ["hackernews", "stackoverflow", "github", "crossref"])
def test_one_healthy_provider_retains_its_records(healthy_provider):
    calls = []

    def transport(request):
        host = httpx.URL(json.loads(request.content)["url"]).host
        provider = {"hn.algolia.com": "hackernews", "api.stackexchange.com": "stackoverflow",
                    "api.github.com": "github", "api.crossref.org": "crossref"}[host]
        calls.append(provider)
        if provider != healthy_provider:
            return httpx.Response(503)
        return public_response(provider_payload(provider == "stackoverflow")
                               if provider in {"hackernews", "stackoverflow"}
                               else supplemental_payload(provider))

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards, _ = collect("password manager for teams", client, "http://m5")
    assert {card.source for card in cards} == {healthy_provider}
    assert len(calls) <= 8


def test_all_four_providers_unavailable_is_bounded():
    calls = []

    def transport(request):
        assert str(request.url) == "http://m5/fetch"
        calls.append(json.loads(request.content)["url"])
        return httpx.Response(503)

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        cards, _ = collect("password manager for teams", client, "http://m5")
    assert cards == []
    assert len(calls) == 4
