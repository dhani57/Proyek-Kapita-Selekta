from src.retrieval.retriever import BM25Retriever
from src.data.vector_store import VectorStore
import unittest

class TestRetriever(unittest.TestCase):

    def setUp(self):
        self.vector_store = VectorStore()
        self.retriever = BM25Retriever(self.vector_store)

    def test_retrieve_documents(self):
        query = "What are the danger signs during pregnancy?"
        results = self.retriever.retrieve(query)
        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)

    def test_retrieve_empty_query(self):
        query = ""
        results = self.retriever.retrieve(query)
        self.assertEqual(results, [])

    def test_retrieve_non_existent_query(self):
        query = "This query should not return any results."
        results = self.retriever.retrieve(query)
        self.assertEqual(results, [])

if __name__ == '__main__':
    unittest.main()