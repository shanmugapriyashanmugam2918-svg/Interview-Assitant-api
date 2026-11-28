from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model=SentenceTransformer("all-MiniLm-L6-v2")

documents=[
    "how to reset your password",
    "FastApI authentication guide",
    "ReactTutorial",
    "Insurance calin submissions"
]

query = "I forgot my login credentials"

doc_embeddings =model.encode(documents)
query_embeddings = model.encode([query])

scores = cosine_similarity (query_embeddings , doc_embeddings)

for doc , score in zip(documents,scores[0]):
    print (f"{score:.4f}-{doc}")

best_match = scores.argmax()
print("\n best Match")
print(documents[best_match])