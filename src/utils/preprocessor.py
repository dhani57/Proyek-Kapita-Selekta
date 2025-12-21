def preprocess_text(text):
    # Basic text preprocessing steps
    text = text.strip()  # Remove leading and trailing whitespace
    text = text.replace('\n', ' ')  # Replace newlines with spaces
    text = ' '.join(text.split())  # Remove extra spaces
    return text

def split_text_into_chunks(text, chunk_size=700, overlap=150):
    # Split text into chunks with specified size and overlap
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap  # Move start index for next chunk
    return chunks

def clean_and_chunk_text(text):
    # Clean and chunk the input text
    cleaned_text = preprocess_text(text)
    return split_text_into_chunks(cleaned_text)