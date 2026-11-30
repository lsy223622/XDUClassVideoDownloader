"""Mocked Core platform contracts."""

import pytest


def test_update_check_failure_allows_start(monkeypatch):
    from xduclassvideodownloader.core import platform as platform_module

    class FailingSession:
        def get(self, *args, **kwargs):
            raise RuntimeError("offline")

    monkeypatch.setattr(platform_module, "create_session", lambda: FailingSession())
    assert platform_module.check_update() is True


def test_platform_auth_headers_require_explicit_cookies():
    from xduclassvideodownloader.core.platform import get_authenticated_headers

    try:
        get_authenticated_headers()
    except ValueError as exc:
        assert "认证" in str(exc)
    else:
        raise AssertionError("platform must not resolve auth state implicitly")


@pytest.mark.parametrize(
    ("extra_cookies", "expected_fid"),
    [({}, "16820"), ({"fid": ""}, "16820"), ({"fid": "12345"}, "12345")],
    ids=["missing-fid", "empty-fid", "explicit-fid"],
)
def test_platform_auth_headers_format_explicit_cookies(extra_cookies, expected_fid):
    from xduclassvideodownloader.core.platform import get_authenticated_headers

    headers = get_authenticated_headers({"_d": "a", "UID": "b", "vc3": "c", **extra_cookies})
    assert headers["Cookie"] == f"fid={expected_fid}; _d=a; UID=b; vc3=c"
