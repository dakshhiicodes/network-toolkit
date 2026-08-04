import pytest

from network_toolkit.dns import dns_lookup


def test_dns_lookup_valid_domain():
    # Arrange
    domain = "amazon.com"

    # Act
    result = dns_lookup(domain)

    # Assert
    assert result["domain"] == domain
    assert isinstance(result["addresses"], list)
    assert result["count"] > 0
    assert result["count"] == len(result["addresses"])


def test_dns_lookup_empty_domain():
    # Arrange
    domain = ""

    # Act & Assert
    with pytest.raises(ValueError, match="domain cannot be empty."):
        dns_lookup(domain)


def test_dns_lookup_whitespace_domain():
    # Arrange
    domain = "      "

    # Act & Assert
    with pytest.raises(ValueError, match="domain cannot be empty."):
        dns_lookup(domain)


def test_dns_lookup_invalid_domain():
    # Arrange
    domain = "this-domain-should-never-exist-123456789.com"

    # Act & Assert
    with pytest.raises(ValueError, match="Unable to resolve domain"):
        dns_lookup(domain)


def test_dns_lookup_trailing_spaces():
    # Arrange
    domain = "google.com "

    # Act
    result = dns_lookup(domain)

    # Assert
    assert result["domain"] == "google.com"
    assert result["count"] > 0