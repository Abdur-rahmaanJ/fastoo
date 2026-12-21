from fastoo.api.validators import (
    is_alpha_num_underscore,
    is_empty_str,
    is_valid_slug,
    is_valid_url,
)


def test_valid_urls():
    valid = [
        "https://example.com",
        "http://localhost:8000/path",
        "ftp://files.example.org/x",
        "example.com/foo?bar=1#baz",
        "192.168.1.1",
        "http://[::1]:8080/",
        "https://sub-domain.example.co.uk/a/b/c",
    ]
    for url in valid:
        assert is_valid_url(url), url


def test_invalid_urls():
    invalid = [
        "not a url",
        "http://",
        "exa mple.com",
        "http://example..com",
        "://x.com",
        "http://-bad-.com",
        "",
    ]
    for url in invalid:
        assert not is_valid_url(url), url


def test_is_alpha_num_underscore():
    assert is_alpha_num_underscore("module_1")
    assert not is_alpha_num_underscore("module-1")
    assert not is_alpha_num_underscore("module 1")


def test_is_empty_str():
    assert is_empty_str("   ")
    assert not is_empty_str("x")


def test_is_valid_slug():
    assert is_valid_slug("good-day-1")
    assert not is_valid_slug("bad day")
    assert not is_valid_slug("bad/day")
