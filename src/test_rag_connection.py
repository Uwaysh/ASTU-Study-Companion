from llama_index.core import Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama

print("Loading embedding model...")

Settings.embed_model = HuggingFaceEmbedding(
    model_name="BAAI/bge-small-en-v1.5",
    device="cpu"
)

print("Loading language model...")

Settings.llm = Ollama(
    model="llama3.2:1b",
    request_timeout=120.0
)

print("Both models connected successfully!")