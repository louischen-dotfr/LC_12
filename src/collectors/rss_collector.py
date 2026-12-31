import feedparser
from utils.normalization import normalize_record


def collect_rss(feed_url):
    feed = feedparser.parse(feed_url)
    records = []

    for entry in feed.entries:
        image_url = None

        if entry.get("media_content"):
            image_url = entry["media_content"][0].get("url")

        record = normalize_record(
            source="rss",
            title=entry.get("title"),
            text=entry.get("summary"),
            image_url=image_url,
            article_url=entry.get("link"),
            published_at=entry.get("published"),
            extraction_method="rss",
        )

        records.append(record)

    return records