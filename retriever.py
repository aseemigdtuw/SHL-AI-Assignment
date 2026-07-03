import json
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load catalog
with open("catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

print(f"Loaded {len(catalog)} assessments")

# Prepare searchable documents
documents = []

for item in catalog:
    text = " ".join([
        item.get("name", ""),
        item.get("description", ""),
        " ".join(item.get("keys", [])),
        " ".join(item.get("job_levels", [])),
        " ".join(item.get("languages", []))
    ])
    documents.append(text)

# Create embeddings once during startup
embeddings = model.encode(documents)


def retrieve_assessments(query, top_k=5):
    query_embedding = model.encode([query])

    similarities = cosine_similarity(
        query_embedding,
        embeddings
    )[0]

    ranked_indices = similarities.argsort()[::-1][:top_k]

    recommendations = []

    for idx in ranked_indices:
        item = catalog[idx]

        recommendations.append({
            "name": item.get("name", ""),
            "url": item.get("link", ""),
            "test_type": ", ".join(item.get("keys", [])),
            "duration": item.get("duration", ""),
            "remote": item.get("remote", ""),
            "adaptive": item.get("adaptive", "")
        })

    return recommendations