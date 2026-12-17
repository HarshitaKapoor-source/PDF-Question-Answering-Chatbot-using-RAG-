# PDF Question Answering Chatbot using RAG

## Project Overview

This project is a PDF Question Answering Chatbot that allows users to upload a PDF document and ask questions related to its content.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from the uploaded document and generate answers using the Google Gemini API.

## Features

- Upload PDF documents.
- Extract text from PDF files.
- Divide extracted text into smaller chunks.
- Store document chunks in ChromaDB.
- Retrieve relevant text based on user questions.
- Generate answers using Google Gemini API.
- Display matching source sections from the PDF.

## Technologies Used

- Python
- Streamlit
- ChromaDB
- Google Gemini API
- PyPDF
- Google GenAI SDK

## How It Works

1. **PDF Upload:** The user uploads a PDF document through the Streamlit interface.
2. **Text Extraction:** PyPDF extracts text from the document.
3. **Text Chunking:** The extracted text is divided into smaller chunks with overlapping sections.
4. **Embedding and Storage:** ChromaDB creates embeddings using its default embedding function and stores the text chunks.
5. **Information Retrieval:** When the user asks a question, ChromaDB retrieves the most relevant chunks.
6. **Answer Generation:** The retrieved text and question are sent to the Gemini API.
7. **Output:** The chatbot displays the generated answer along with the matching source sections.

## Project Structure

```text
PDF_RAG_Chatbot/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd PDF_RAG_Chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Generate an API key through [Google AI Studio](https://aistudio.google.com/apikey).

Set the API key in PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your actual API key.

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## Learning Outcomes

- Understanding the basic RAG workflow.
- Working with PDF text extraction.
- Understanding text chunking and overlap.
- Using vector databases for information retrieval.
- Integrating an LLM API into a Python application.
- Building an interactive application using Streamlit.

## Limitations

- The application works with PDFs containing selectable text. Scanned PDFs require OCR.
- Answers depend on the information retrieved from the uploaded document.
- The current ChromaDB client uses in-memory storage, so documents need to be uploaded again after restarting the application.
- Gemini API usage is subject to the provider's model availability and usage limits.

## Future Improvements

- Support multiple PDF uploads.
- Add persistent vector database storage.
- Improve document retrieval.
- Add chat history.
- Support additional document formats.

## Author

Harshita Kapoor