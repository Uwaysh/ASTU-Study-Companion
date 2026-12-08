
import streamlit as st
from src.rag_backend import get_query_engine, ask_question

# Page configuration
st.set_page_config(
    page_title="ASTU Study Companion",
    page_icon="📚",
    layout="wide"
)

# Load the RAG engine only once
@st.cache_resource
def load_rag_engine():
    return get_query_engine()

# App interface
st.title("📚 ASTU Study Companion")
st.subheader("Your AI-powered academic study assistant")

st.write(
    "Ask questions about your ASTU lecture materials. "
    "The assistant will retrieve relevant information "
    "and generate an answer based on your documents."
)

st.divider()

question = st.text_input(
    "Ask a question about your lecture materials:",
    placeholder="Example: What is a signal?"
)

if st.button("Ask", type="primary"):
    if question.strip():

        try:
            with st.spinner("Searching your lecture materials..."):

                query_engine = load_rag_engine()
                answer, sources = ask_question(
                    query_engine,
                    question
                )

            st.subheader("Answer")
            st.write(answer)

            st.divider()
            st.subheader("📖 Sources")

            if sources:
                for source in sources:
                    st.write(
                        f"**Document:** {source['filename']}"
                    )
                    st.write(
                        f"**Page:** {source['page']}"
                    )
                    st.divider()
            else:
                st.info("No source documents were returned.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter a question.")
