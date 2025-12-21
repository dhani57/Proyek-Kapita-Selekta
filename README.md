# Pregnancy Assistant Chatbot

## Overview
The Pregnancy Assistant Chatbot is a conversational AI application designed to provide information and support regarding pregnancy nutrition and danger signs. Utilizing a Retrieval-Augmented Generation (RAG) architecture, the chatbot retrieves relevant information from a knowledge base and generates responses to user queries.

## Features
- **RAG Architecture**: Combines retrieval and generation for accurate and context-aware responses.
- **Pregnancy Knowledge Base**: Access to a comprehensive database of pregnancy-related information.
- **User-Friendly Interface**: A simple chat interface for easy interaction.
- **Safety Guidelines**: Ensures responses adhere to safety protocols for pregnancy-related inquiries.

## Project Structure
```
pregnancy-assistant-chatbot
├── src
│   ├── __init__.py
│   ├── main.py
│   ├── chatbot
│   │   ├── __init__.py
│   │   ├── rag_engine.py
│   │   └── response_generator.py
│   ├── data
│   │   ├── __init__.py
│   │   ├── vector_store.py
│   │   └── embeddings.py
│   ├── retrieval
│   │   ├── __init__.py
│   │   ├── document_loader.py
│   │   └── retriever.py
│   ├── llm
│   │   ├── __init__.py
│   │   └── model_interface.py
│   ├── utils
│   │   ├── __init__.py
│   │   ├── preprocessor.py
│   │   └── validators.py
│   └── api
│       ├── __init__.py
│       └── routes.py
├── data
│   ├── raw
│   │   └── pregnancy_knowledge_base.txt
│   └── processed
├── tests
│   ├── __init__.py
│   ├── test_rag_engine.py
│   └── test_retriever.py
├── notebooks
│   └── data_exploration.ipynb
├── config
│   └── config.yaml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/pregnancy-assistant-chatbot.git
   ```
2. Navigate to the project directory:
   ```
   cd pregnancy-assistant-chatbot
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Start the application:
   ```
   streamlit run src/main.py
   ```
2. Open your web browser and go to `http://localhost:8501` to interact with the chatbot.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments
- Special thanks to the contributors and the community for their support in developing this project.