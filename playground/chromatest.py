import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(name="Interview_docs")
collection.add(
    ids=["1", "2", "3"],
    documents=[
        "FastApi authentication guide",
        "React hooks tutorial",
        "Insurance Claims submission process",
    ],
    metadatas=[
        {"topic": "auth", "category": "backend"},
        {"topic": "hooks", "category": "frontend"},
        {"topic": "insurance", "category": "claims"},
    ]
)
print("Document Added Successfully")

results = collection.query(
    query_texts=[
        "How JWT login works"
    ],
    n_results=1,
    where={"topic": "auth"}
)
print (f"The Results : {results['documents'][0][0]}")
# collection.delete(ids=["1"])
print (collection.count())