from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma


FILE_PATH = "data/processed.txt"

with open(FILE_PATH, "r", encoding="utf-8") as file:
    text = file.read()
    
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_text(text)

docs = []
for chunk in texts:
    docs.append(Document(page_content=chunk))
    
# print("\n-----\n".join(texts[:3]))

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")

vector_store = Chroma(
    collection_name="regulamin",
    embedding_function=embeddings,
    persist_directory="./data/chroma_langchain_db")
vector_store.add_documents(documents=texts)
similar_docs = vector_store.similarity_search("zniżka studencka")

print("similar-docs", similar_docs)




