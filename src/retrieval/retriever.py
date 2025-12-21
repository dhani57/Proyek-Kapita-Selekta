from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
import numpy as np
import os

class Retriever:
    def __init__(self, documents):
        self.documents = documents
        self.bm25 = None
        self.embeddings_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.embeddings = None

    def preprocess_documents(self):
        return [doc.lower().split() for doc in self.documents]

    def initialize_bm25(self):
        tokenized_docs = self.preprocess_documents()
        self.bm25 = BM25Okapi(tokenized_docs)

    def compute_embeddings(self):
        self.embeddings = self.embeddings_model.encode(self.documents, convert_to_tensor=True)

    def retrieve(self, query, top_k=5):
        if self.bm25 is None:
            self.initialize_bm25()
        tokenized_query = query.lower().split()
        bm25_scores = self.bm25.get_scores(tokenized_query)
        top_bm25_indices = np.argsort(bm25_scores)[-top_k:][::-1]

        if self.embeddings is None:
            self.compute_embeddings()
        query_embedding = self.embeddings_model.encode(query, convert_to_tensor=True)
        cosine_scores = np.dot(self.embeddings[top_bm25_indices], query_embedding) / (
            np.linalg.norm(self.embeddings[top_bm25_indices], axis=1) * np.linalg.norm(query_embedding)
        )
        final_scores = bm25_scores[top_bm25_indices] + cosine_scores.numpy()
        top_indices = np.argsort(final_scores)[-top_k:][::-1]

        return [self.documents[i] for i in top_indices]