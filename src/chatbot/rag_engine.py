from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.llms import Ollama
from langchain.prompts import PromptTemplate
from regex import template

template = """
You are a friendly midwife.
Answer the question based on the context below.

Context:
{context}

Question:
{question}

Answer in a clear and friendly way:
"""

class RAGEngine:
    def __init__(self, vector_store_path: str):
        # 1. Setup Embeddings
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        # 2. Setup Vector Store (CHROMA)
        self.vector_store = Chroma(
            persist_directory=vector_store_path,
            embedding_function=self.embeddings
        )
        
        # 3. Setup LLM (OLLAMA)
        self.llm = Ollama(
            model="llama3",  # pastikan sudah: ollama pull llama2
            temperature=0.3
        )
        
        # 4. Prompt Template
        self.prompt_template = PromptTemplate(
            template=template,
            input_variables=["context", "question"]  # ✅ WAJIB ADA DUA
            
        )
        
        # 5. RetrievalQA Chain
        self.qa_chain = RetrievalQA.from_chain_type(
    llm=self.llm,
    chain_type="stuff",
    retriever=self.vector_store.as_retriever(),
    chain_type_kwargs={
        "prompt": self.prompt_template,
        "document_variable_name": "context"
    }
)


    def get_answer(self, question: str):
        return self.qa_chain.run(question)
