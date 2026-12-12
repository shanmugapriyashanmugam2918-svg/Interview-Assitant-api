from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = TextLoader("policy.txt")
documents = loader.load()

Splitter = RecursiveCharacterTextSplitter(
    chunk_size =100,
    chunk_overlap =20
)

chunks = Splitter.split_documents(documents)
print("Total chunks:",len(chunks))

for i , chunk in enumerate(chunks):
    print(f"\nChunk{i+1}")
    print(chunk.page_content)