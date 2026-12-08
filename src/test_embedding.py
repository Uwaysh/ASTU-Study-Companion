from llama_index.embeddings.huggingface import HuggingFaceEmbedding

print("Loading embedding model...")

embed_model = HuggingFaceEmbedding(
    model_name="BAAI/bge-small-en-v1.5",
    device="cpu"
)

print("Embedding model loaded!")

text = "Time dilation occurs when an object moves at a high speed."

vector = embed_model.get_text_embedding(text)

print("Embedding created successfully!")
print("Vector length:", len(vector))
print("First five values:", vector[:5])