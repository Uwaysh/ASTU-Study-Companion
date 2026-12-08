
from llama_index.core.prompts import PromptTemplate


def create_query_engine(index):

    prompt = PromptTemplate(
        """You are an academic assistant for ASTU students.

Answer the question using ONLY the supplied lecture context.

STRICT RULES:
1. Give a direct, concise answer.
2. Do not add facts that are not in the context.
3. Do not confuse different concepts or definitions.
4. Do not invent examples or explanations.
5. Do not contradict yourself.
6. If the context does not contain the answer, say:
   "The provided lecture materials do not contain enough information to answer this question."
7. Do not say information is missing if the context already contains the answer.

LECTURE CONTEXT:
{context_str}

STUDENT QUESTION:
{query_str}

ANSWER:
"""
    )

    return index.as_query_engine(
        similarity_top_k=3,
        text_qa_template=prompt
    )
