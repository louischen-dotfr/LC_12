import logging
from pathlib import Path


def configure_logging():
    log_directory = Path("data/logs")
    log_directory.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler(
                log_directory / "extraction.log",
                encoding="utf-8"
            ),
            logging.StreamHandler()
        ],
    )