from sentence_transformers import SentenceTransformer

def load_embeddings_model(model_name='all-MiniLM-L6-v2'):
    model = SentenceTransformer(model_name)
    return model

def generate_embeddings(texts, model):
    embeddings = model.encode(texts, convert_to_tensor=True)
    return embeddings

def save_embeddings(embeddings, file_path):
    torch.save(embeddings, file_path)

def load_embeddings(file_path):
    return torch.load(file_path)