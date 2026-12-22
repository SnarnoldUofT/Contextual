
import os
import pymupdf
import numpy as np
import faiss
from google.genai import types


EMBEDDING_MODEL = os.getenv(
    "GEMINI_EMBEDDING_MODEL",
    "gemini-embedding-001"
)


# Extract text and page numbers from PDFs
def extract_pdf(file_bytes, filename):

    pages = []

    with pymupdf.open(
        stream=file_bytes,
        filetype="pdf"
    ) as document:

        for page_number, page in enumerate(document):

            text = page.get_text().strip()

            if text:
                pages.append({
                    "text": text,
                    "source": filename,
                    "page": page_number + 1
                })

    return pages


# Divide documents into overlapping chunks
def chunk_documents(
    pages,
    chunk_size=180,
    overlap=35
):

    if not 0 <= overlap < chunk_size:
        raise ValueError("Invalid chunk overlap.")

    chunks = []

    for page in pages:

        words = page["text"].split()

        for start in range(
            0,
            len(words),
            chunk_size - overlap
        ):

            chunk = " ".join(
                words[start:start + chunk_size]
            )

            if chunk.strip():

                chunks.append({
                    "text": chunk,
                    "source": page["source"],
                    "page": page["page"]
                })

            if start + chunk_size >= len(words):
                break

    return chunks


# Generate semantic embeddings
def generate_embeddings(
    client,
    texts,
    task_type="RETRIEVAL_DOCUMENT"
):

    vectors = []

    for start in range(0, len(texts), 20):

        batch = texts[start:start + 20]

        response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=batch,
            config=types.EmbedContentConfig(
                task_type=task_type,
                output_dimensionality=768
            )
        )

        vectors.extend(
            embedding.values
            for embedding in response.embeddings
        )

    embeddings = np.array(
        vectors,
        dtype="float32"
    )

    faiss.normalize_L2(embeddings)

    return embeddings


# Build the vector search index
def build_index(client, chunks):

    if not chunks:
        raise ValueError(
            "No readable document text found."
        )

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    embeddings = generate_embeddings(
        client,
        texts
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index


# Retrieve relevant document passages
def retrieve(
    client,
    query,
    index,
    chunks,
    top_k=5
):

    query_vector = generate_embeddings(
        client,
        [query],
        task_type="RETRIEVAL_QUERY"
    )

    scores, indices = index.search(
        query_vector,
        min(top_k, len(chunks))
    )

    results = []

    for score, idx in zip(
        scores[0],
        indices[0]
    ):

        if idx >= 0:

            result = chunks[int(idx)].copy()

            result["score"] = float(score)

            results.append(result)

    return results


# Prepare retrieved information for Gemini
def build_context(results):

    sections = []

    for number, result in enumerate(
        results,
        start=1
    ):

        sections.append(
            f"[Source {number}]\n"
            f"Document: {result['source']}\n"
            f"Page: {result['page']}\n"
            f"Content: {result['text']}"
        )

    return "\n\n".join(sections)
