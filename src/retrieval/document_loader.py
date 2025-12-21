from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os

class DocumentLoader:
    def __init__(self, pdf_path):
        self.pdf_path = pdf_path

    def load_documents(self):
        loader = PyPDFLoader(self.pdf_path)
        documents = loader.load()
        return documents

    def split_documents(self, documents, chunk_size=700, overlap=150):
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap)
        split_docs = text_splitter.split_documents(documents)
        return split_docs

    def save_documents(self, split_docs, output_dir='./vectorstore'):
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        for i, doc in enumerate(split_docs):
            with open(os.path.join(output_dir, f'document_{i}.txt'), 'w') as f:
                f.write(doc.page_content)

# Example usage:
# loader = DocumentLoader('data/Buku_KIA.pdf')
# documents = loader.load_documents()
# split_docs = loader.split_documents(documents)
# loader.save_documents(split_docs)