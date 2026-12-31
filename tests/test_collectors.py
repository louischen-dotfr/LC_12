from collectors.newsapi_collector import collect_newsapi
from collectors.rss_collector import collect_rss
from collectors.website_collector import scrape_article


class FakeResponse:
    def __init__(self, payload=None, text="", content_type="text/html"):
        self._payload = payload
        self.text = text
        self.content = text.encode()
        self.headers = {"Content-Type": content_type}
        self.status_code = 200

    def json(self):
        return self._payload

    def raise_for_status(self):
        return None


def test_newsapi_collector_normalizes_api_response(monkeypatch):
    response = FakeResponse({"articles": [{"title": "Titre", "description": "Texte", "url": "https://example.com", "urlToImage": None}]})
    monkeypatch.setattr("collectors.newsapi_collector.requests.get", lambda *args, **kwargs: response)

    records = collect_newsapi("key", "query", "fr", 1, 5)

    assert len(records) == 1
    assert records[0]["modality"] == "text_only"


def test_rss_collector_extracts_text_and_image():
    feed = """<?xml version="1.0"?><rss version="2.0"><channel><item><title>Titre RSS</title><description>Résumé</description><link>https://example.com/rss</link><enclosure url="https://example.com/image.jpg" type="image/jpeg"/></item></channel></rss>"""
    # feedparser reads a local XML file, avoiding any external network call.
    from pathlib import Path
    import tempfile

    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "feed.xml"
        path.write_text(feed, encoding="utf-8")
        records = collect_rss(str(path))

    assert len(records) == 1
    assert records[0]["title"] == "Titre RSS"
    assert records[0]["modality"] == "text_only"


def test_website_scraper_extracts_html(monkeypatch):
    html = '<html><body><h1>Titre</h1><article><p>Texte 1</p><p>Texte 2</p></article><meta property="og:image" content="https://example.com/image.jpg"></body></html>'
    monkeypatch.setattr("collectors.website_collector.requests.get", lambda *args, **kwargs: FakeResponse(text=html))

    record = scrape_article("https://example.com/article")

    assert record["title"] == "Titre"
    assert record["text"] == "Texte 1 Texte 2"
    assert record["modality"] == "text_image"
