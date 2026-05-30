import requests
from bs4 import BeautifulSoup
from app.embeddings import store_embeddings

def scrape_url(url: str) -> str:
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()
    return soup.get_text(separator="\n", strip=True)

def chunk_text(text: str):
    words = text.split()
    chunks = []
    size = 100
    overlap = 20
    for i in range(0, len(words), size - overlap):
        chunk = " ".join(words[i:i+size])
        if chunk:
            chunks.append(chunk)
    return chunks

def ingest_url(url: str) -> str:
    print(f"[INFO] Scraping: {url}")
    text = scrape_url(url)
    chunks = chunk_text(text)
    print(f"[INFO] Storing {len(chunks)} chunks...")
    store_embeddings(chunks, url)
    return f"Successfully processed {len(chunks)} chunks from {url}"