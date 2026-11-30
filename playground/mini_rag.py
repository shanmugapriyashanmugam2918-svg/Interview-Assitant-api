import chromadb
from ollama import chat
from pathlib import Path

policy_path = Path(__file__).with_name("policy.txt")
with policy_path.open("r", encoding="utf-8") as file:
    document = file.read()

chunk_size = 100
chunks = [document[i : i + chunk_size] for i in range(0, len(document), chunk_size)]

print("the chunks", len(chunks))
for index, chunk in enumerate(chunks):
    print(f"\nChunk{index}")
    print(chunk)
client = chromadb.PersistentClient(path=str(Path(__file__).with_name("chroma_db")))


collection = client.get_or_create_collection(name="company_policy")
collection.upsert(ids=["policy1"], documents=[document])

print("Document Added Successfully")
question = "How many annual leave days does an employee have in a year?"
results = collection.query(query_texts=[question], n_results=1)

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
