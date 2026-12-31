from urllib.parse import urlparse
import hashlib


def build_id(source: str, article_url: str, title: str) -> str:
    value = f"{source}|{article_url}|{title}"
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:16]


def normalize_record(
    source,
    title,
    text,
    image_url,
    article_url,
    published_at=None,
    author=None,
    extraction_method="unknown",
):
    domain = urlparse(article_url).netloc if article_url else None

    modality = "text_image" if image_url else "text_only"

    return {
        "id": build_id(source, article_url or "", title or ""),
        "source": source,
        "title": title or "",
        "text": text or "",
        "image_url": image_url,
        "local_image_path": None,
        "article_url": article_url or "",
        "published_at": published_at,
        "author": author,
        "domain": domain,
        "language": None,
        "modality": modality,
        "label": None,
        "label_source": None,
        "extraction_method": extraction_method,
    }