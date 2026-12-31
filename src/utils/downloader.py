import logging
from pathlib import Path

import requests


logger = logging.getLogger(__name__)


def download_image(image_url, output_path, timeout=15):
    if not image_url:
        logger.debug("Aucune image à télécharger")
        return None

    logger.info("Téléchargement image | url=%s", image_url)

    try:
        response = requests.get(image_url, timeout=timeout)
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")

        if not content_type.startswith("image/"):
            logger.warning(
                "URL ignorée : contenu non-image | content_type=%s",
                content_type,
            )
            return None

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(response.content)

        logger.info(
            "Image téléchargée | path=%s | size=%d octets",
            path,
            len(response.content),
        )

        return str(path)

    except requests.RequestException:
        logger.exception(
            "Échec du téléchargement image | url=%s",
            image_url,
        )
        return None