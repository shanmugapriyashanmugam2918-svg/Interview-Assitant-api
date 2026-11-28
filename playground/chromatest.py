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
)
print("Document Added Successfully")

results = collection.query(
    query_texts=[
        "How JWT login works"
    ],
    n_results=1
)
print (f"The Results : {results['documents'][0][0]}")
print (collection.count())