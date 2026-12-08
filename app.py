from src.retrieval import create_query_engine
from llama_index.core import StorageContext, load_index_from_storage
from llama_index.readers.file import PptxReader
import os

from llama_index.core import (
    Settings,
    SimpleDirectoryReader,
    VectorStoreIndex,
)
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.prompts import PromptTemplate
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama


# ==========================================
# 1. CONFIGURE AI MODELS
# ==========================================

print("Loading AI models...")

Settings.embed_model = HuggingFaceEmbedding(
    model_name="BAAI/bge-small-en-v1.5",
    device="cpu"
)

Settings.llm = Ollama(
    model="llama3.2:1b",
    request_timeout=600.0
)
Settings.node_parser = SentenceSplitter(
    chunk_size=512,
    chunk_overlap=50
)


# ==========================================
# 2. LOAD ASTU PDF DOCUMENTS
# ==========================================

DATA_DIR = "./data"
STORAGE_DIR = "./storage"


def build_index():

    print("\nLoading ASTU lecture PDFs...")

    lecture_files = [
    os.path.join(DATA_DIR, file)
    for file in os.listdir(DATA_DIR)
    if file.lower().endswith((".pdf", ".pptx"))
]
    if not lecture_files:
        raise ValueError("No PDF files found inside the data folder.")

    documents = SimpleDirectoryReader(
    input_files=lecture_files,
    file_extractor={
        ".pptx": PptxReader()
    }
).load_data()
    print(f"Loaded {len(documents)} PDF pages.")

    # ======================================
    # 3. CREATE SEARCHABLE VECTOR INDEX
    # ======================================

    print("\nBuilding knowledge index...")

    index = VectorStoreIndex.from_documents(
        documents,
        show_progress=True
    )

    # Save index
    os.makedirs(STORAGE_DIR, exist_ok=True)

    index.storage_context.persist(
        persist_dir=STORAGE_DIR
    )

    print("\nKnowledge index saved successfully!")

    return index
def load_or_build_index():

    index_file = os.path.join(STORAGE_DIR, "docstore.json")

    if os.path.exists(index_file):
        print("\nLoading existing ASTU knowledge index...")

        storage_context = StorageContext.from_defaults(
            persist_dir=STORAGE_DIR
        )

        return load_index_from_storage(storage_context)

    return build_index()

# ==========================================
# 4. CREATE QUESTION-ANSWERING SYSTEM
# ==========================================

def main():

    print("\n" + "=" * 45)
    print("       ASTU STUDY COMPANION")
    print("=" * 45)

    try:

        index = load_or_build_index()
        query_engine = create_query_engine(index)

        print("\nYour ASTU documents are ready!")
        print("Type 'exit' to close the application.\n")

        # ==================================
        # 5. ASK QUESTIONS
        # ==================================

        while True:

            question = input("\nAsk an ASTU question: ").strip()

            if question.lower() == "exit":
                print("Thank you for using ASTU Study Companion!")
                break

            if not question:
                continue

            print("\nSearching your lecture documents...\n")

            response = query_engine.query(question)

            print("ANSWER:")
            print(response)

            print("\nSOURCES:")

            for node in response.source_nodes:

                metadata = node.metadata

                filename = metadata.get(
                    "file_name", "Unknown document"
                )

                page = metadata.get(
                    "page_label", "Unknown page"
                )

                print(f"- {filename}, Page {page}")

            print("\n" + "-" * 45)


    except Exception as error:

        print("\nAPPLICATION ERROR:")
        print(error)


if __name__ == "__main__":
    main()
