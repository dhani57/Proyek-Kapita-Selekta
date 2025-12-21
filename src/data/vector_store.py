from chromadb import Client
from chromadb.config import Settings

class VectorStore:
    def __init__(self, db_path='./vectorstore'):
        self.client = Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory=db_path))
        self.collection = self.client.get_or_create_collection("pregnancy_embeddings")

    def add_embeddings(self, embeddings, metadata):
        self.collection.add(embeddings=embeddings, documents=metadata)

    def query(self, query_embedding, n_results=5):
        results = self.collection.query(query_embeddings=[query_embedding], n_results=n_results)
        return results

    def persist(self):
        self.client.persist()