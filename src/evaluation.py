
from llama_index.core import StorageContext, load_index_from_storage
from llama_index.embeddings.huggingface import HuggingFaceEmbedding


def main():

    print("Loading ASTU knowledge index...")

    embed_model = HuggingFaceEmbedding(
        model_name="BAAI/bge-small-en-v1.5",
        device="cpu"
    )

    storage_context = StorageContext.from_defaults(
        persist_dir="./storage"
    )

    index = load_index_from_storage(
        storage_context,
        embed_model=embed_model
    )

    retriever = index.as_retriever(
        similarity_top_k=5
    )

    questions = [
    "What is the definition of a signal?",
    "What is a discrete-time signal?",
    "What is a continuous-time signal?",
    "What is network analysis?"
]
    print("\nASTU RETRIEVAL EVALUATION")

    for question in questions:

        print("\nQUESTION:", question)

        results = retriever.retrieve(question)

        print("Retrieved chunks:", len(results))

        for number, result in enumerate(results, 1):

            metadata = result.node.metadata

            print("\nResult:", number)
            print("Score:", result.score)
            print("Source:", metadata.get("file_name", "Unknown"))
            print("Page:", metadata.get("page_label", "Unknown"))
            print("Text:", result.node.text[:200])


if __name__ == "__main__":
    main()
