import logging
import requests

from utils.normalization import normalize_record


logger = logging.getLogger(__name__)


def collect_newsapi(api_key, query, language, page_size, timeout):
    logger.info(
        "Appel NewsAPI | query=%s | language=%s | page_size=%d",
        query,
        language,
        page_size,
    )

    response = requests.get(
        "https://newsapi.org/v2/everything",
        params={
            "apiKey": api_key,
            "q": query,
            "language": language,
            "pageSize": page_size,
        },
        timeout=timeout,
    )

    logger.info(
        "Réponse NewsAPI | status_code=%d",
        response.status_code,
    )

    response.raise_for_status()

    articles = response.json().get("articles", [])

    logger.info(
        "Articles reçus depuis NewsAPI : %d",
        len(articles),
    )

    records = []

    for article in articles:
        record = normalize_record(
            source="newsapi",
            title=article.get("title"),
            text=article.get("description"),
            image_url=article.get("urlToImage"),
            article_url=article.get("url"),
            published_at=article.get("publishedAt"),
            author=article.get("author"),
            extraction_method="api",
        )

        records.append(record)

    image_count = sum(
        record["modality"] == "text_image"
        for record in records
    )

    logger.info(
        "NewsAPI normalisée | total=%d | avec_image=%d | texte_seul=%d",
        len(records),
        image_count,
        len(records) - image_count,
    )

    return records