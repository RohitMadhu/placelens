import json

import pytest

from placelens import app as app_module


def test_lookup_place_trims_query(monkeypatch):
    def fake_get_values(query):
        return {"query": query}

    monkeypatch.setattr(app_module, "get_values", fake_get_values)

    assert app_module.lookup_place("  Costco Wholesale Yangjae  ") == {
        "query": "Costco Wholesale Yangjae"
    }


def test_lookup_place_rejects_empty_query():
    with pytest.raises(ValueError, match="Missing required query value"):
        app_module.lookup_place("   ")


def test_main_prints_json_result(monkeypatch, capsys):
    monkeypatch.setattr(
        app_module,
        "lookup_place",
        lambda query: {"title": query, "address": "Seoul"},
    )

    exit_code = app_module.main(["Costco Wholesale Yangjae"])

    assert exit_code == 0
    captured = capsys.readouterr()
    assert json.loads(captured.out) == {
        "title": "Costco Wholesale Yangjae",
        "address": "Seoul",
    }
    assert captured.err == ""


def test_main_reports_upstream_error(monkeypatch, capsys):
    def raise_error(_query):
        raise app_module.GoogleRequestError("HTTP Error 429")

    monkeypatch.setattr(app_module, "lookup_place", raise_error)

    exit_code = app_module.main(["Costco Wholesale Yangjae"])

    assert exit_code == 3
    captured = capsys.readouterr()
    assert json.loads(captured.err) == {
        "error": "Upstream Google request failed",
        "details": "HTTP Error 429",
    }
    assert captured.out == ""
