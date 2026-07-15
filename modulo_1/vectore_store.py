from langchain_community.vectorstores import FAISS
from langchain_cohere import CohereEmbeddings

def create_vectorstore(chunks):
    embeddings = CohereEmbeddings(model="embed-english-v3.0")

    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore