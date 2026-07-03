import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open("catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

print(f"Loaded {len(catalog)} assessments")

documents = []

for item in catalog:
    documents.append(
        " ".join([
            item.get("name", ""),
            item.get("description", ""),
            " ".join(item.get("keys", [])),
            " ".join(item.get("job_levels", [])),
            " ".join(item.get("languages", []))
        ])
    )

vectorizer = TfidfVectorizer(stop_words="english")

document_vectors = vectorizer.fit_transform(documents)


def retrieve_assessments(query, top_k=5):
    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(
        query_vector,
        document_vectors
    )[0]

    ranked = similarities.argsort()[::-1][:top_k]

    recommendations = []

    for idx in ranked:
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