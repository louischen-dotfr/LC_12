from utils.source_config import get_authorized_rss_feeds, load_sources


def test_load_sources_and_apply_defaults(test_tmp_path):
    path = test_tmp_path / "sources.toml"
    path.write_text('[[rss_feeds]]\nname = "test"\nurl = "https://rss.test/feed"\nauthorized = true\n', encoding="utf-8")

    sources = load_sources(path)

    assert len(sources["rss_feeds"]) == 1
    assert sources["websites"] == []
    assert sources["dataset_sources"] == []
    assert sources["fact_check_sources"] == []


def test_only_authorized_feeds_are_returned():
    sources = {
        "rss_feeds": [
            {"name": "ok", "url": "https://rss.test/ok", "authorized": True},
            {"name": "no", "url": "https://rss.test/no", "authorized": False},
            {"name": "missing-url", "authorized": True},
        ]
    }

    feeds = get_authorized_rss_feeds(sources)

    assert [feed["name"] for feed in feeds] == ["ok"]
