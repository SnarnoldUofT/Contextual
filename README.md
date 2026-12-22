
# ◈ Contextual

**Intelligence with context.**

Contextual is a conversational AI knowledge assistant that uses Retrieval-Augmented Generation (RAG) to enable intelligent, document-grounded conversations.

Users can upload PDF documents, ask questions, retrieve relevant information through semantic search, and receive AI-generated responses with source citations.

## Features

- Real-time AI response streaming
- Context-aware conversation memory
- Multiple independent chat sessions
- Multi-document PDF processing
- Semantic search using vector embeddings
- FAISS vector indexing and retrieval
- Retrieval-Augmented Generation (RAG)
- Document citations with page references
- Retrieved passages and similarity scores
- Conversation export
- Session-level rate limiting
- Custom dark interface
- Environment-based API credential management

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | User interface |
| Google Gemini | Generative AI |
| Gemini Embeddings | Semantic text representation |
| FAISS | Vector indexing and similarity search |
| PyMuPDF | PDF text extraction |
| NumPy | Numerical vector processing |
| Git & GitHub | Version control |

## System Architecture

```mermaid
flowchart TD
    A[PDF Upload] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Gemini Embeddings]
    D --> E[FAISS Vector Index]
    F[User Question] --> G[Query Embedding]
    G --> H[Semantic Search]
    E --> H
    H --> I[Retrieved Context]
    I --> J[Gemini Language Model]
    F --> J
    J --> K[Response with Citations]
```

## Project Structure

```text
Contextual/
├── app.py
├── rag.py
├── styles.py
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    └── config.toml
```

## Local Installation

Clone the repository:

```bash
git clone https://github.com/SnarnoldUofT/Contextual.git
cd Contextual
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
```

Launch the application:

```bash
streamlit run app.py
```

## Privacy and Limitations

- Conversations and document indexes are session-based.
- Document text and questions are transmitted to Google Gemini for processing.
- API credentials are excluded from version control.
- Session-level request limits provide basic usage protection.
- Scanned PDFs requiring OCR are not currently supported.
- AI-generated responses and citations should be independently verified.

## Future Improvements

- Local embedding models
- Persistent conversation storage
- User authentication
- Support for additional document formats
- Automated retrieval evaluation
- Advanced citation validation

## Author

**Sneha Nair**

Computer Engineering | University of Toronto

GitHub: https://github.com/SnarnoldUofT
