import chromadb
from ollama import chat
from pathlib import Path

chunk_size = 100
policy_paths = [
    Path(__file__).with_name("policy.txt"),
    Path(__file__).with_name("claim_policy.txt"),
    Path(__file__).with_name("cancellation_policy.txt"),
    Path(__file__).with_name("premium_policy.txt"),
]

client = chromadb.PersistentClient(path=str(Path(__file__).with_name("chroma_db")))
collection_name = "company_policy"

collection = client.get_or_create_collection(name=collection_name)

for policy_path in policy_paths:
    document = policy_path.read_text(encoding="utf-8")
    chunks = [
        document[i : i + chunk_size]
        for i in range(0, len(document), chunk_size)
    ]
    print(f"{policy_path.name} chunks:", len(chunks))

    for index, chunk in enumerate(chunks):
        collection.upsert(
            ids=[f"{policy_path.stem}_chunk_{index}"],
            documents=[chunk],
            metadatas=[{"policy_type": policy_path.stem}],
        )

# result = collection.get(ids=["policy_chunk_5"], include=["documents"])
# print("chunk_5:", result["documents"][0])
print("Document Added Successfully")
print("Record Stored",collection.count())
question = "How do I request cancellation, and when does it take effect?"
results = collection.query(
    query_texts=[question],
    n_results=3,
    # where={"policy_type": "cancellation_policy"},
)

print(results)
context = "\n".join(results["documents"][0])
# print(f"The Results : {context}")

prompt = f"""Answer the question only using the context below.
Do not add information that is not present in the context.

Context:
{context}

Question:
{question}
"""
response = chat(model="llama3.2", messages=[{"role": "user", "content": prompt}])

print(response.message.content)
