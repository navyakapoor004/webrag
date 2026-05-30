import faiss
import numpy as np
import pickle
import os
from sentence_transformers import SentenceTransformer

DATA_DIR = "./data"
os.makedirs(DATA_DIR, exist_ok=True)

model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text: str):
    return model.encode(text).tolist()

def store_embeddings(chunks: list, url: str):
    embeddings = [get_embedding(chunk) for chunk in chunks]
    vectors = np.array(embeddings, dtype="float32")

    index = faiss.IndexFlatL2(len(vectors[0]))
    index.add(vectors)

    safe_name = url.replace("https://", "").replace("/", "_").replace(".", "_")[:50]
    faiss.write_index(index, f"{DATA_DIR}/{safe_name}.index")

    with open(f"{DATA_DIR}/{safe_name}.chunks", "wb") as f:
        pickle.dump(chunks, f)

def search_similar(query: str, url: str, top_k: int = 5):
    safe_name = url.replace("https://", "").replace("/", "_").replace(".", "_")[:50]
    index = faiss.read_index(f"{DATA_DIR}/{safe_name}.index")

    with open(f"{DATA_DIR}/{safe_name}.chunks", "rb") as f:
        chunks = pickle.load(f)

    query_vec = np.array([get_embedding(query)], dtype="float32")
    _, indices = index.search(query_vec, top_k)

    return [chunks[i] for i in indices[0] if i < len(chunks)]