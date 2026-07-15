from langchain_community.document_loaders import PyPDFLoader

def load_documents_from_directory(directory_path):

    loader = PyPDFLoader(directory_path)

    doc = loader.load()

    return doc