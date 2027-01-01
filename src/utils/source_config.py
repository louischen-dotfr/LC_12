import tomllib
from pathlib import Path


DEFAULT_SOURCES_PATH = Path("config/sources.toml")


def load_sources(path=DEFAULT_SOURCES_PATH):
    """Charge les sources depuis un fichier YAML."""
    source_path = Path(path)

    if not source_path.exists():
        raise FileNotFoundError(f"Fichier de sources introuvable : {source_path}")

    with source_path.open("rb") as file:
        sources = tomllib.load(file)

    sources.setdefault("rss_feeds", [])
    sources.setdefault("websites", [])
    sources.setdefault("dataset_sources", [])
    sources.setdefault("fact_check_sources", [])
    return sources


def get_authorized_rss_feeds(sources):
    """Retourne les flux RSS explicitement autorisés."""
    return [
        feed for feed in sources.get("rss_feeds", [])
        if feed.get("url") and feed.get("authorized", False)
    ]
