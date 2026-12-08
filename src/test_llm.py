from llama_index.llms.ollama import Ollama

llm = Ollama(
    model="llama3.2:1b",
    request_timeout=120.0
)

response = llm.complete(
    "In artificial intelligence, what does RAG stand for? "
    "Explain Retrieval-Augmented Generation in two simple sentences."
)

print(response)
