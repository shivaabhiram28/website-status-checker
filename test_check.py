
import json

import requests

import check


def test_invalid_url_returns_down():
    result = check.check_site(
        "https://this-domain-does-not-exist-12345.com"
    )

    assert result["status"] == "DOWN"
    assert result["status_code"] == "N/A"


def test_load_sites_skips_blank_lines(tmp_path):
    sites_file = tmp_path / "sites.txt"

    sites_file.write_text(
        "https://google.com\n\nhttps://github.com\n  \n",
        encoding="utf-8"
    )

    result = check.load_sites(sites_file)

    assert result == [
        "https://google.com",
        "https://github.com"
    ]


def test_save_history_appends_results(tmp_path):
    history_file = tmp_path / "history.json"

    old_result = [{"site": "https://google.com", "status": "UP"}]

    with open(history_file, "w") as file:
        json.dump(old_result, file)

    new_result = [{"site": "https://github.com", "status": "UP"}]

    check.save_history(new_result, str(history_file))

    with open(history_file, "r") as file:
        history = json.load(file)

    assert len(history) == 2
    assert history[1]["site"] == "https://github.com"


def test_check_site_http_error_returns_down(monkeypatch):
    class FakeResponse:
        status_code = 500

    def fake_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(requests, "get", fake_get)

    result = check.check_site("https://example.com")

    assert result["status"] == "DOWN"
    assert result["status_code"] == 500
