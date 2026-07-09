import streamlit as st
from utils.pdf_reader import extract_text_from_pdf
from utils.llm import ask_llm
from utils.chunker import chunk_text
from vector_store.vector_db import create_vector_store, search_chunks
from utils.agent import agent_decision

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="AI",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "index" not in st.session_state:
    st.session_state.index = None
    st.session_state.stored_chunks = None
    st.session_state.bm25 = None
    st.session_state.metadata = None
    st.session_state.processed = False
    st.session_state.file_names = []

# ---------------- UI ----------------

st.title("AI Research Assistant")
st.write("Upload documents and ask questions.")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

question = st.text_input("Ask a question")

# ---------------- PROCESS PDFs ONLY ONCE ----------------

if uploaded_files:

    current_files = [file.name for file in uploaded_files]

    if current_files != st.session_state.file_names:
        st.session_state.processed = False
        st.session_state.file_names = current_files

    if not st.session_state.processed:

        all_chunks = []

        with st.spinner("Processing PDFs and creating vector store..."):

            for uploaded_file in uploaded_files:

                st.write(f"Processing: {uploaded_file.name}")

                pages = extract_text_from_pdf(uploaded_file)

                chunks = chunk_text(
                    pages,
                    uploaded_file.name
                )

                all_chunks.extend(chunks)

            st.success("PDF text extracted successfully!")
            st.write(f"Total chunks created: {len(all_chunks)}")

            index, stored_chunks, bm25, metadata = create_vector_store(
                all_chunks
            )

            st.session_state.index = index
            st.session_state.stored_chunks = stored_chunks
            st.session_state.bm25 = bm25
            st.session_state.metadata = metadata

            st.session_state.processed = True

            st.success("Vector store created successfully!")

# ---------------- QUESTION ANSWERING ----------------

if st.button("Submit"):

    if not question:
        st.warning("Please enter a question.")

    else:

        decision=agent_decision(
            question,
            False
        )

        if st.session_state.processed and decision!= "calculator":
            decision="retrieval"

        

        st.write("Decision =", decision)
        st.write("Processed =", st.session_state.processed)


        # ---------- CALCULATOR ----------

        if decision == "calculator":

            try:

                expression = (
                    question.lower()
                    .replace("calculate", "")
                    .replace("what is", "")
                    .strip()
                )

                result = eval(expression)

                st.subheader("Calculator Result")
                st.write(result)

            except Exception:
                st.error("Invalid calculation.")

        # ---------- DOCUMENT MODE ----------

        elif st.session_state.processed:

            full_document_keywords = [
                "summarize",
                "summary",
                "overview",
                "compare",
                "comparison",
                "difference",
                "differences",
                "analyze",
                "analyse",
                "review",
                "evaluate"
            ]

            # Use full documents for summary/comparison
            if any(
                keyword in question.lower()
                for keyword in full_document_keywords
            ):

                relevant_chunks = list(
                    zip(
                        st.session_state.stored_chunks,
                        st.session_state.metadata
                    )
                )

            # Use RAG retrieval for factual questions
            else:

                relevant_chunks = search_chunks(
                    question,
                    st.session_state.index,
                    st.session_state.stored_chunks,
                    st.session_state.bm25,
                    st.session_state.metadata,
                    top_k=15
                )

            context = "\n\n".join(
                [
                    f"DOCUMENT: {meta['document']} | PAGE: {meta['page']}\n{chunk}"
                    for chunk, meta in relevant_chunks
                ]
            )

            answer = ask_llm(
                question,
                context
            )

            st.subheader("Answer")
            st.write(answer)

            with st.expander("Sources"):
                for _, meta in relevant_chunks:
                    st.write(
                        f"Document: {meta['document']} | "
                        f"Page: {meta['page']}"
                    )

        # ---------- GENERAL LLM ----------

        else:

            answer = ask_llm(
                question,
                ""
            )

            st.subheader("Answer")
            st.write(answer)