from network_toolkit.dns import dns_lookup


def test_live_dns_lookup():
    result = dns_lookup("amazon.com")

    assert result["domain"] == "amazon.com"
    assert result["count"] > 0
    assert len(result["addresses"]) == result["count"]