from langchain_community.document_loaders import TextLoader

loader = TextLoader("policy.txt")
documents = loader.load()
print(documents)