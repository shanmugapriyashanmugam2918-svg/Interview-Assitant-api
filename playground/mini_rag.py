import chromadb
from ollama import chat
from pathlib import Path

policy_path = Path(__file__).with_name("policy.txt")
with policy_path.open("r", encoding="utf-8") as file:
    document = file.read()

chunk_size = 100
chunks = [document[i : i + chunk_size] for i in range(0, len(document), chunk_size)]

print("the chunks", len(chunks))

client = chromadb.PersistentClient(path=str(Path(__file__).with_name("chroma_db")))
collection_name = "company_policy"

# Deletes the collection and all its stored records.
client.delete_collection(name=collection_name)
collection = client.get_or_create_collection(name=collection_name)

for index, chunk in enumerate(chunks):
    collection.upsert(ids=[f"chunk_{index}"], documents=[chunk])

result = collection.get(ids=["chunk_5"], include=["documents"])
print("chunk_5:", result["documents"][0])
print("Document Added Successfully")
print("Record Stored",collection.count())
question = "Security issues reported to which team?"
results = collection.query(query_texts=[question], n_results=1)

print(results)
context = results["documents"][0][0]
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
