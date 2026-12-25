from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

# Document Loader
loader = TextLoader("policy.txt")
documents = loader.load()
# Split Documents
Splitter = RecursiveCharacterTextSplitter(
    chunk_size =100,
    chunk_overlap =20
)

llm = OllamaLLM(model="llama3.2")

chunks = Splitter.split_documents(documents)
# create embeddings
embeddings = OllamaEmbeddings(model="nomic-embed-text")
#Store in Chroma
vector_store = Chroma.from_documents(documents=chunks,embedding=embeddings,persist_directory="./chroma_langchain")

# create retriver
retriever = vector_store.as_retriever(
    search={"k":3}
)
question = "how many days leave i have?"
results = retriever.invoke(question)
print ("\n retrived Documents")
print("="*50)

for doc in results:
    print(doc.page_content)
    print("-"*50)

#build context

context = "\n".join(
    [doc.page_content for doc in results]
)

#Prompt template 
template = """
You are an HR Policy Assistant.

Answer the question using only the provide context.

Context:{context}

Question:{question}

Answer:
"""

prompt = PromptTemplate(
template=template,
input_variables=["context","question"]
)

#Format prompt

final_prompt = prompt.format(
    context=context,
    question=question
)

print("\nGenerated prompt:")
print("="*50)

response = llm.invoke(final_prompt)
print(response)
