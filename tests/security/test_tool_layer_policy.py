from services.knowledge.tool_layer import ToolLayer


def test_tool_layer_rejects_private_hosts_and_unapproved_domains() -> None:
    tool = ToolLayer({"example.com"})
    for url in ("http://127.0.0.1/admin", "https://not-example.com/page"):
        try:
            tool.fetch(url, lambda _: (200, "body"))
        except PermissionError:
            pass
        else:
            raise AssertionError(f"policy accepted {url}")
