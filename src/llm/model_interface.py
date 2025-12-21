from langchain import OpenAI

class ModelInterface:
    def __init__(self, model_name="gpt-3.5-turbo"):
        self.model = OpenAI(model_name=model_name)

    def generate_response(self, prompt):
        response = self.model(prompt)
        return response['choices'][0]['text'].strip() if 'choices' in response else None

    def set_model(self, model_name):
        self.model = OpenAI(model_name=model_name)