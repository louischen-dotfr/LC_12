from dataclasses import dataclass
from typing import Optional


@dataclass
class Publication:
    id: str
    source: str
    title: str
    text: str
    image_url: Optional[str]
    local_image_path: Optional[str]
    article_url: str
    published_at: Optional[str]
    author: Optional[str]
    domain: Optional[str]
    language: Optional[str]
    modality: str
    label: Optional[str]
    label_source: Optional[str]
    extraction_method: str