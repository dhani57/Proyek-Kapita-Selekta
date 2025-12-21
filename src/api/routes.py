from flask import Blueprint, request, jsonify
from src.chatbot.rag_engine import RagEngine

api_bp = Blueprint('api', __name__)
rag_engine = RagEngine()

@api_bp.route('/ask', methods=['POST'])
def ask():
    data = request.json
    question = data.get('question', '')
    
    if not question:
        return jsonify({'error': 'Question is required'}), 400
    
    answer = rag_engine.get_answer(question)
    return jsonify({'answer': answer})