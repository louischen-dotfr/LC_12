import requests
from bs4 import BeautifulSoup
from utils.normalization import normalize_record


def scrape_article(url, timeout=15):
    response = requests.get(
        url,
        timeout=timeout,
        headers={"User-Agent": "CheckItAI-research-bot/1.0"},
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    title_tag = soup.find("h1")
    paragraphs = soup.select("article p")
    image_tag = soup.find("meta", property="og:image")

    title = title_tag.get_text(" ", strip=True) if title_tag else ""
    text = " ".join(
        paragraph.get_text(" ", strip=True)
        for paragraph in paragraphs
    )
    image_url = image_tag.get("content") if image_tag else None

    return normalize_record(
        source="website",
        title=title,
        text=text,
        image_url=image_url,
        article_url=url,
        extraction_method="scraping",
    )