import uuid
import streamlit as st

from document_reader import extract_text, split_text
from rag_engine import store_chunks
from chat_engine import ask_question


st.set_page_config(
    page_title="Secure AI Document Chatbot",
    page_icon="🔐"
)

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

st.title("🔐 Secure AI Document Chatbot")

st.write("Upload PDFs and ask questions about their content.")


# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "document_ready" not in st.session_state:
    st.session_state.document_ready = False


# Multiple PDF upload
uploaded_files = st.file_uploader(
    "Upload your PDF documents",
    type=["pdf"],
    accept_multiple_files=True
)



if uploaded_files:

    st.write("Selected PDFs:")

    for file in uploaded_files:
        st.write("📄", file.name)

    if st.button("Process PDFs"):

        total_chunks = 0

        with st.spinner("Processing PDFs..."):

            for uploaded_file in uploaded_files:

                pdf_bytes = uploaded_file.getvalue()

                text = extract_text(pdf_bytes)

                if not text.strip():
                    st.warning(
                        f"No readable text in {uploaded_file.name}"
                    )
                    continue

                chunks = split_text(text)

                count = store_chunks(
                    chunks,
                    uploaded_file.name,
                    st.session_state.session_id
                )

                total_chunks += count

            if total_chunks > 0:
                st.session_state["document_ready"] = True

                st.success(
                    f"Successfully processed {total_chunks} chunks!"
                )
            else:
                st.error("No readable PDF content was processed.")



# Chat section
if st.session_state.document_ready:

    st.divider()
    st.subheader("💬 Chat with your documents")

    # Display previous messages
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.write(message["content"])

            if message["role"] == "assistant" and message.get("sources"):
                with st.expander("View answer sources"):
                    for source in message["sources"]:
                        st.write(
                            f"📄 {source['source']} "
                            f"- Chunk {source['chunk_number']}"
                        )

    # Ask a new question
    question = st.chat_input("Ask something about your PDFs...")

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching PDFs and generating answer..."):

                answer, sources = ask_question(
                    question,
                    st.session_state.session_id
                )

            st.write(answer)

            if sources:
                with st.expander("View answer sources"):
                    for source in sources:
                        st.write(
                            f"📄 {source['source']} "
                            f"- Chunk {source['chunk_number']}"
                        )

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer,
            "sources": sources
        })
