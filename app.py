import os
import uuid

import chromadb
import streamlit as st
from google import genai
from pypdf import PdfReader


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"

db = chromadb.Client()


def make_chunks(text, size=800, overlap=150):
    """Split the PDF text into smaller, overlapping sections."""
    chunks = []
    start = 0

    while start < len(text):
        part = text[start:start + size].strip()
        if part:
            chunks.append(part)
        start += size - overlap

    return chunks


st.title("PDF Question Answering Chatbot")
st.write("Upload a PDF and ask questions about its content.")

pdf = st.file_uploader("Choose a PDF file", type="pdf")

if pdf is not None:
    if st.session_state.get("pdf_name") != pdf.name:
        reader = PdfReader(pdf)

        # Extract selectable text from every page.
        pdf_text = "\\n".join(
            page.extract_text() or "" for page in reader.pages
        )

        if not pdf_text.strip():
            st.error(
                "No readable text found. Scanned PDFs need OCR first."
            )
            st.stop()

        chunks = make_chunks(pdf_text)

        # ChromaDB stores the chunks and creates embeddings for retrieval.
        collection = db.create_collection(name=str(uuid.uuid4()))
        collection.add(
            documents=chunks,
            ids=[str(i) for i in range(len(chunks))]
        )

        st.session_state.collection = collection
        st.session_state.pdf_name = pdf.name
        st.session_state.pop("last_answer", None)
        st.session_state.pop("last_sources", None)

    st.success(f"PDF ready: {pdf.name}")
    question = st.text_input("Ask something about the PDF")

    if st.button("Get answer"):
        if not question.strip():
            st.warning("Please type a question first.")

        elif not GEMINI_API_KEY:
            st.error(
                "GEMINI_API_KEY was not found. Set it in the terminal "
                "and restart the app."
            )

        else:
            # Retrieve the four chunks most relevant to the question.
            search_result = st.session_state.collection.query(
                query_texts=[question],
                n_results=4
            )

            matching_chunks = search_result["documents"][0]
            context = "\\n\\n".join(matching_chunks)

            if not context.strip():
                st.warning("No relevant text was found in the PDF.")
            else:
                # Ask Gemini to answer only from the retrieved PDF text.
                client = genai.Client(api_key=GEMINI_API_KEY)

                try:
                    response = client.models.generate_content(
                        model=MODEL,
                        contents=(
                            "Answer using only the PDF context below. "
                            "If the answer is not in the context, say it "
                            "is not mentioned in the document.\\n\\n"
                            f"PDF context:\\n{context}\\n\\n"
                            f"Question: {question}"
                        ),
                        config={"max_output_tokens": 500}
                    )

                    if response.text:
                        st.session_state.last_answer = response.text
                        st.session_state.last_sources = matching_chunks
                    else:
                        st.error("Gemini did not return a text answer.")

                except Exception as error:
                    st.error(f"Could not generate an answer: {error}")

    # Keep the answer visible after Streamlit reruns the page.
    if "last_answer" in st.session_state:
        st.subheader("Answer")
        st.write(st.session_state.last_answer)

        with st.expander("See matching parts of the PDF"):
            for number, source in enumerate(
                st.session_state.last_sources, start=1
            ):
                st.markdown(f"**Source {number}**")
                st.write(source)

else:
    st.info("Upload a PDF to get started.")
