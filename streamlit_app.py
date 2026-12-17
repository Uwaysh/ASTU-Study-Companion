
import streamlit as st
from src.rag_backend import get_query_engine, ask_question

st.set_page_config(
    page_title="ASTU Study Companion",
    page_icon="📚",
    layout="centered"
)

st.title("📚 ASTU Study Companion")
st.subheader("Your AI-powered academic study assistant")

st.write(
    "Ask questions about your ASTU lecture materials "
    "and get simple academic explanations."
)

with st.sidebar:
    st.title("About")
    st.write("ASTU Study Companion")
    st.write("Powered by LlamaIndex and Ollama.")
    st.write("- ASTU lecture retrieval")
    st.write("- Academic question answering")

@st.cache_resource
def load_rag():
    return get_query_engine()

try:
    query_engine = load_rag()
    st.success("ASTU Knowledge Base Ready")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask a question about your ASTU notes..."
    )

    if question:
        st.session_state.messages.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Searching your ASTU notes..."):
                answer, sources = ask_question(
                    query_engine, question
                )

                st.markdown(answer)

                if sources:
                    with st.expander("Sources"):
                        for source in sources:
                            st.write(
                                f"- {source['filename']}, "
                                f"Page {source['page']}"
                            )

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

except Exception as error:
    st.error(f"Could not start ASTU Study Companion: {error}")

        st.warning("Please enter a question.")
