from langchain.chat_models import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

class ResponseGenerator:
    def __init__(self, model_name="gpt-3.5-turbo"):
        self.llm = ChatOpenAI(model_name=model_name)
        self.prompt_template = PromptTemplate(
            input_variables=["context", "question"],
            template="You are a friendly midwife. Based on the following context, answer the question:\n\nContext: {context}\n\nQuestion: {question}\n\nAnswer:"
        )
        self.chain = LLMChain(llm=self.llm, prompt=self.prompt_template)

    def generate_response(self, context, question):
        response = self.chain.run(context=context, question=question)
        return response.strip()