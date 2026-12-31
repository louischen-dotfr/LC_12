from utils.validation import validate_record


def test_valid_text_only_record():
    record = {"title": "Titre", "text": "Texte", "article_url": "https://example.com", "modality": "text_only"}

    assert validate_record(record) == []


def test_empty_record_is_rejected():
    errors = validate_record({"title": "", "text": "", "article_url": ""})

    assert "texte_absent" in errors
    assert "url_absente" in errors


def test_text_image_without_image_is_rejected():
    errors = validate_record({"title": "Titre", "text": "Texte", "article_url": "https://example.com", "modality": "text_image", "image_url": None})

    assert errors == ["image_incoherente"]
