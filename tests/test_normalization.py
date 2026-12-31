from utils.normalization import normalize_record


def test_normalize_text_only_record():
    record = normalize_record(
        source="test",
        title="Titre",
        text="Contenu",
        image_url=None,
        article_url="https://example.com/article",
        extraction_method="test",
    )

    assert record["source"] == "test"
    assert record["modality"] == "text_only"
    assert record["domain"] == "example.com"
    assert record["image_url"] is None
    assert len(record["id"]) == 16


def test_normalize_text_image_record():
    record = normalize_record(
        source="test",
        title="Titre",
        text="Contenu",
        image_url="https://example.com/image.jpg",
        article_url="https://example.com/article",
        extraction_method="test",
    )

    assert record["modality"] == "text_image"
    assert record["image_url"].endswith("image.jpg")


def test_same_input_produces_same_id():
    first = normalize_record("test", "Titre", "Texte", None, "https://example.com")
    second = normalize_record("test", "Titre", "Autre texte", None, "https://example.com")

    assert first["id"] == second["id"]
