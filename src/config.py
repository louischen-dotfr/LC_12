import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
NEWS_QUERY = os.getenv("NEWS_QUERY", "actualité")
NEWS_LANGUAGE = os.getenv("NEWS_LANGUAGE", "fr")
NEWS_PAGE_SIZE = int(os.getenv("NEWS_PAGE_SIZE", "50"))
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "15"))