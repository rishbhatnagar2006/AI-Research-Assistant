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

st.title("AI Research Assistant")
st.write("Upload documents and ask questions.")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

question = st.text_input("Ask a question")

if st.button("Submit"):

    if question:
        # ---------- STAGE 7 AGENT ----------
        decision = agent_decision(question)
        st.write(f"Agent Decision: {decision}")

        # ---------- DIRECT LLM ----------
        if decision == "llm":
            answer = ask_llm(question, "")

            st.subheader("Answer")
            st.write(answer)

        # ---------- RAG ----------
        elif uploaded_files:
            all_chunks = []

            # -------- PROCESS ALL PDFs --------
            for uploaded_file in uploaded_files:
                st.write(f"Processing: {uploaded_file.name}")

                pages = extract_text_from_pdf(uploaded_file)

                print(f"\n===== PDF: {uploaded_file.name} =====")

                for p in pages:
                    print(p["text"][:500])

                chunks = chunk_text(
                    pages,
                    uploaded_file.name
                )

                print(f"Chunks from {uploaded_file.name}: {len(chunks)}")

                all_chunks.extend(chunks)
                print("Current total chunks:", len(all_chunks))

            # -------- DEBUG ALL CHUNKS --------
            print("\n===== ALL CHUNKS =====")
            for chunk in all_chunks[:5]:
                print(chunk["document"], chunk["page"])
                print(chunk["chunk"][:200])
                print("----------------")

            st.success("PDF text extracted successfully!")
            st.write(f"Total chunks created: {len(all_chunks)}")

            # -------- VECTOR STORE --------
            index, stored_chunks, bm25, metadata = create_vector_store(all_chunks)

            # -------- SEARCH --------
            relevant_chunks = search_chunks(
                question,
                index,
                stored_chunks,
                bm25,
                metadata,
                top_k=15
            )

            print("\n===== RETRIEVED CHUNKS =====")
            for chunk, meta in relevant_chunks:
                print(meta["document"], meta["page"])
                print(chunk[:300])
                print("----------------")

            # -------- FILTER BY CANDIDATE --------
            filtered_chunks = []
            q = question.lower()

            for chunk, meta in relevant_chunks:
                doc_name = meta["document"].lower()

                if "rishabh" in q and "rishabh" in doc_name:
                    filtered_chunks.append((chunk, meta))

                elif "akansha" in q and "akansha" in doc_name:
                    filtered_chunks.append((chunk, meta))

            if len(filtered_chunks) == 0:
                filtered_chunks = relevant_chunks

            print("\n===== FILTERED CHUNKS =====")
            for chunk, meta in filtered_chunks:
                print(meta["document"], meta["page"])
                print("----------------")

            # -------- CONTEXT --------
            context = "\n\n".join([
                f"DOCUMENT: {meta['document']} | PAGE: {meta['page']}\n{chunk}"
                for chunk, meta in filtered_chunks
            ])

            st.subheader("Retrieved Context")
            st.write(context)

            # -------- LLM WITH CONTEXT --------
            answer = ask_llm(question, context)

            st.subheader("Answer")
            st.write(answer)

            # -------- SOURCES --------
            st.subheader("Sources")
            for chunk, meta in filtered_chunks:
                st.write(
                    f"Document: {meta['document']} | Page: {meta['page']}"
                )

        else:
            st.warning("Please upload PDFs for document-based questions.")

    else:
        st.warning("Please enter a question.")