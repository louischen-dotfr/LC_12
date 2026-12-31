import logging

from utils.logging_config import configure_logging
from config import (
    NEWS_API_KEY,
    NEWS_QUERY,
    NEWS_LANGUAGE,
    REQUEST_TIMEOUT,
)
from collectors.newsapi_collector import collect_newsapi
from collectors.rss_collector import collect_rss
from utils.validation import validate_record
from utils.source_config import get_authorized_rss_feeds, load_sources


logger = logging.getLogger(__name__)


def main():
    configure_logging()

    logger.info("Démarrage du pipeline d'extraction")

    try:
        newsapi_records = collect_newsapi(
            api_key=NEWS_API_KEY,
            query=NEWS_QUERY,
            language=NEWS_LANGUAGE,
            page_size=50,
            timeout=REQUEST_TIMEOUT,
        )

        logger.info(
            "NewsAPI : %d publications récupérées",
            len(newsapi_records)
        )

    except Exception:
        logger.exception("Échec de la collecte NewsAPI")
        newsapi_records = []

    rss_records = []
    try:
        sources = load_sources()
        rss_feeds = get_authorized_rss_feeds(sources)
        logger.info("Flux RSS configurés : %d", len(rss_feeds))

        for feed in rss_feeds:
            try:
                feed_records = collect_rss(feed["url"])
                rss_records.extend(feed_records)
                logger.info(
                    "RSS | source=%s | publications=%d",
                    feed.get("name", feed["url"]),
                    len(feed_records),
                )
            except Exception:
                logger.exception("Échec de la collecte RSS | source=%s", feed.get("name", feed["url"]))
    except Exception:
        logger.exception("Échec du chargement de la configuration des sources")

    records = newsapi_records + rss_records

    valid_records = []
    rejected_count = 0

    for record in records:
        errors = validate_record(record)

        if errors:
            rejected_count += 1
            logger.warning(
                "Publication rejetée | id=%s | erreurs=%s",
                record.get("id"),
                errors,
            )
        else:
            valid_records.append(record)

    text_only_count = sum(
        record["modality"] == "text_only"
        for record in valid_records
    )

    text_image_count = sum(
        record["modality"] == "text_image"
        for record in valid_records
    )

    logger.info("Publications totales : %d", len(records))
    logger.info("Publications valides : %d", len(valid_records))
    logger.info("Publications rejetées : %d", rejected_count)
    logger.info("Publications textuelles seules : %d", text_only_count)
    logger.info("Publications texte + image : %d", text_image_count)

    logger.info("Fin du pipeline d'extraction")


if __name__ == "__main__":
    main()
