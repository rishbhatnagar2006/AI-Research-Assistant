import streamlit as st
from utils.query_rewriter import rewrite_query
from utils.pdf_reader import extract_text_from_pdf
from utils.llm import ask_llm
from utils.chunker import chunk_text
from vector_store.vector_db import create_vector_store, search_chunks
from utils.agent import agent_decision

from memory.memory import (
    update_memory,
    get_memory_value
)

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="AI",
    layout="wide"
)



if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "index" not in st.session_state:
    st.session_state.index = None
    st.session_state.stored_chunks = None
    st.session_state.bm25 = None
    st.session_state.metadata = None
    st.session_state.processed = False
    st.session_state.file_names = []



st.title("AI Research Assistant")
st.write("Upload documents and ask questions.")

update_memory(
    "last_project",
    "AI Research Assistant"
)



uploaded_files = st.sidebar.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

question = st.text_input("Ask a question")



if uploaded_files:

    update_memory(
        "last_document_type",
        "pdf"
    )

    current_files = [file.name for file in uploaded_files]

    if current_files != st.session_state.file_names:
        st.session_state.processed = False
        st.session_state.file_names = current_files

    if not st.session_state.processed:

        all_chunks = []

        with st.spinner(
            "Processing PDFs and creating vector store..."
        ):

            for uploaded_file in uploaded_files:

                st.write(
                    f"Processing: {uploaded_file.name}"
                )

                update_memory(
                    "uploaded_domains",
                    uploaded_file.name
                )

                pages = extract_text_from_pdf(
                    uploaded_file
                )

                chunks = chunk_text(
                    pages,
                    uploaded_file.name
                )

                all_chunks.extend(chunks)

            st.success(
                "PDF text extracted successfully!"
            )

            st.write(
                f"Total chunks created: {len(all_chunks)}"
            )

            index, stored_chunks, bm25, metadata = (
                create_vector_store(all_chunks)
            )

            st.session_state.index = index
            st.session_state.stored_chunks = stored_chunks
            st.session_state.bm25 = bm25
            st.session_state.metadata = metadata

            st.session_state.processed = True

            st.success(
                "Vector store created successfully!"
            )



if st.button("Submit"):

    if not question:
        st.warning(
            "Please enter a question."
        )

    else:

        
        update_memory(
            "favorite_topics",
            question
        )

        

        if question.lower() == "what was my last project":
            st.write(
                get_memory_value(
                    "last_project"
                )
            )
            st.stop()

        if question.lower() == "which document did i upload last":
            st.write(
                get_memory_value(
                    "last_document_used"
                )
            )
            st.stop()

        if question.lower() == "which tool did you use last":
            st.write(
                get_memory_value(
                    "last_tool_used"
                )
            )
            st.stop()

        

        decision = agent_decision(
            question,
            False
        )

        if (
            st.session_state.processed
            and decision != "calculator"
        ):
            decision = "retrieval"

        update_memory(
            "last_tool_used",
            decision
        )

        

        if decision == "calculator":

            try:

                expression = (
                    question.lower()
                    .replace(
                        "calculate",
                        ""
                    )
                    .replace(
                        "what is",
                        ""
                    )
                    .strip()
                )

                result = eval(expression)

                st.subheader(
                    "Calculator Result"
                )

                st.write(result)

            except Exception:
                st.error(
                    "Invalid calculation."
                )

        

        elif (
            decision == "retrieval"
            and st.session_state.processed
        ):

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

            else:

                rewritten_question = rewrite_query(
                    question
                )

                relevant_chunks = search_chunks(
                    rewritten_question,
                    st.session_state.index,
                    st.session_state.stored_chunks,
                    st.session_state.bm25,
                    st.session_state.metadata,
                    top_k=15
                )

            

            if len(relevant_chunks) > 0:

                update_memory(
                    "last_document_used",
                    relevant_chunks[0][1]["document"]
                )

                pages_used = []

                for _, meta in relevant_chunks:
                    pages_used.append(
                        meta["page"]
                    )

                update_memory(
                    "last_pages_used",
                    pages_used
                )

            

            history = "\n".join(
                [
                    f"User: {item['question']}\nAssistant: {item['answer']}"
                    for item in
                    st.session_state.chat_history[-5:]
                ]
            )

            context = "\n\n".join(
                [
                    f"DOCUMENT: {meta['document']} | PAGE: {meta['page']}\n{chunk}"
                    for chunk, meta in relevant_chunks
                ]
            )

            answer = ask_llm(
                question,
                context,
                history
            )

            st.session_state.chat_history.append(
                {
                    "question": question,
                    "answer": answer
                }
            )

            st.subheader("Answer")
            st.write(answer)

            with st.expander(
                "Sources"
            ):

                for _, meta in relevant_chunks:

                    st.write(
                        f"Document: "
                        f"{meta['document']} | "
                        f"Page: "
                        f"{meta['page']}"
                    )

       

        else:

            history = "\n".join(
                [
                    f"User: {item['question']}\nAssistant: {item['answer']}"
                    for item in
                    st.session_state.chat_history[-5:]
                ]
            )

            answer = ask_llm(
                question,
                "",
                history
            )

            st.session_state.chat_history.append(
                {
                    "question": question,
                    "answer": answer
                }
            )

            st.subheader("Answer")
            st.write(answer)