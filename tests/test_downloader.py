from pathlib import Path

from utils.downloader import download_image


class FakeImageResponse:
    headers = {"Content-Type": "image/jpeg"}
    content = b"fake-image-content"

    def raise_for_status(self):
        return None


def test_download_image_saves_valid_image(monkeypatch, test_tmp_path):
    monkeypatch.setattr("utils.downloader.requests.get", lambda *args, **kwargs: FakeImageResponse())
    output = test_tmp_path / "image.jpg"

    result = download_image("https://example.com/image.jpg", output)

    assert result == str(output)
    assert Path(result).read_bytes() == b"fake-image-content"


def test_download_image_rejects_non_image(monkeypatch, test_tmp_path):
    response = FakeImageResponse()
    response.headers = {"Content-Type": "text/html"}
    monkeypatch.setattr("utils.downloader.requests.get", lambda *args, **kwargs: response)

    assert download_image("https://example.com/page", test_tmp_path / "page") is None
