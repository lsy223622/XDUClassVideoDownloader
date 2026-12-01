"""Semester automation CLI contracts."""

from argparse import Namespace
from functools import partial


def test_automation_uses_saved_uid_and_reloads_config_after_confirmation(monkeypatch, tmp_path):
    from xduclassvideodownloader.cli import automation
    from xduclassvideodownloader.core import auth
    from xduclassvideodownloader.core.config import safe_read_config, safe_write_config

    config_file = str(tmp_path / "automation_config.ini")
    auth_file = tmp_path / "auth.ini"
    auth_file.write_text("[AUTH]\n_d = a\nUID = 123456\nvc3 = c\n", encoding="utf-8")
    monkeypatch.setattr(auth, "_runtime_auth_cache", None)
    monkeypatch.setattr(auth, "_read_auth_settings", partial(auth._read_auth_settings, str(auth_file)))
    monkeypatch.setattr(auth, "_read_saved_auth_cookies", partial(auth._read_saved_auth_cookies, str(auth_file)))
    captured = {}
    monkeypatch.setattr(automation, "check_update", lambda: True)
    monkeypatch.setattr(automation, "default_term", lambda: (2026, 1))
    monkeypatch.setattr(
        automation,
        "scan_term_courses",
        lambda user_id, term_year, term_id, auth_cookies: captured.update(
            scan=(user_id, term_year, term_id, auth_cookies)
        )
        or {101: {"courseCode": "CS101", "courseName": "数据结构", "id": 10}},
    )
    monkeypatch.setattr(
        automation,
        "download_courses",
        lambda config, selected_sections, video_type, auth_cookies: captured.update(
            download=(config, selected_sections, video_type, auth_cookies)
        )
        or True,
    )

    def confirm(prompt):
        assert "按回车" in prompt
        assert config_file in prompt
        assert "download" not in captured
        config = safe_read_config(config_file)
        config["101"]["download"] = "no"
        safe_write_config(config, config_file)
        return ""

    monkeypatch.setattr("builtins.input", confirm)
    args = Namespace(uid=None, year=None, term=None, video_type=None, debug=False)
    assert automation.main(args=args, config_file=config_file) is True
    assert captured["scan"][:3] == ("123456", 2026, 1)
    assert captured["download"][0]["DEFAULT"]["user_id"] == "123456"
    assert captured["download"][0]["101"]["download"] == "no"


def test_automation_preserves_disabled_courses_during_update(monkeypatch, tmp_path, capsys):
    from xduclassvideodownloader.cli import automation
    from xduclassvideodownloader.core.config import CaseSensitiveConfigParser, safe_write_config, safe_read_config

    config_file = tmp_path / "automation_config.ini"
    existing = CaseSensitiveConfigParser()
    existing["DEFAULT"] = {"user_id": "123456", "term_year": "2025", "term_id": "2", "video_type": "both"}
    existing["101"] = {"course_code": "OLD", "course_name": "旧名称", "live_id": "9", "download": "no"}
    safe_write_config(existing, str(config_file))
    captured = {}
    monkeypatch.setattr(automation, "check_update", lambda: True)
    monkeypatch.setattr(automation, "get_auth_cookies", lambda: {"_d": "a", "UID": "654321", "vc3": "c"})

    def scan(user_id, *args, **kwargs):
        captured["scan_output"] = capsys.readouterr().out
        captured["uid"] = user_id
        return {101: {"courseCode": "NEW", "courseName": "新名称", "id": 10}}

    monkeypatch.setattr(automation, "scan_term_courses", scan)
    monkeypatch.setattr(
        automation,
        "download_courses",
        lambda config, selected_sections, video_type, auth_cookies: captured.update(config=config) or True,
    )

    args = Namespace(uid=None, year=None, term=None, video_type=None, debug=False)
    assert automation.main(args=args, config_file=str(config_file)) is True
    assert "正在扫描课程列表" in captured["scan_output"]
    assert captured["uid"] == "654321"
    assert captured["config"]["101"]["download"] == "no"
    persisted = safe_read_config(str(config_file))
    assert persisted["101"]["download"] == "no"
    assert persisted["DEFAULT"]["user_id"] == "654321"
