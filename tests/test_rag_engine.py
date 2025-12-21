import unittest
from src.chatbot.rag_engine import RagEngine

class TestRagEngine(unittest.TestCase):
    def setUp(self):
        self.rag_engine = RagEngine()

    def test_initialization(self):
        self.assertIsNotNone(self.rag_engine)

    def test_retrieve_information(self):
        query = "What are the danger signs during pregnancy?"
        result = self.rag_engine.retrieve_information(query)
        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0)

    def test_generate_response(self):
        query = "What should I eat during pregnancy?"
        retrieved_info = ["Fruits, vegetables, whole grains, and lean proteins are important."]
        response = self.rag_engine.generate_response(query, retrieved_info)
        self.assertIsInstance(response, str)
        self.assertIn("important", response)

if __name__ == '__main__':
    unittest.main()