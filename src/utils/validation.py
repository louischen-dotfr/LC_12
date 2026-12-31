def validate_record(record):
    errors = []

    if not record.get("title") and not record.get("text"):
        errors.append("texte_absent")

    if not record.get("article_url"):
        errors.append("url_absente")

    if record.get("modality") == "text_image":
        if not record.get("image_url"):
            errors.append("image_incoherente")

    return errors