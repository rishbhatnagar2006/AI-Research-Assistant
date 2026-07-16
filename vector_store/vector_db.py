from sentence_transformers import SentenceTransformer, CrossEncoder
import faiss
import numpy as np
from rank_bm25 import BM25Okapi


embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def create_vector_store(chunks):

   
    chunk_texts = [
        item["chunk"]
        for item in chunks
        if item["chunk"].strip()
    ]

    print("Chunks length =", len(chunk_texts))

    if len(chunk_texts) == 0:
        raise ValueError(
            "No chunks found! PDF may have no readable text."
        )

    print("First chunk =", chunk_texts[0])

    
    embeddings = embedding_model.encode(
        chunk_texts
    )

    embeddings = np.array(
        embeddings
    ).astype("float32")

    print(
        "Embeddings shape =",
        embeddings.shape
    )

    if len(embeddings.shape) == 1:
        embeddings = embeddings.reshape(
            1,
            -1
        )

    dimension = embeddings.shape[1]

    
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    
    tokenized_chunks = [
        text.lower().split()
        for text in chunk_texts
    ]

    bm25 = BM25Okapi(tokenized_chunks)

   
    metadata = []

    for item in chunks:
        if item["chunk"].strip():
            metadata.append(
                {
                    "page": item["page"],
                    "document": item["document"]
                }
            )

    return (
        index,
        chunk_texts,
        bm25,
        metadata
    )


def search_chunks(
        query,
        index,
        chunks,
        bm25,
        metadata,
        top_k=3
):

   
    query_embedding = embedding_model.encode(
        [query]
    )

    query_embedding = np.array(
        query_embedding
    ).astype("float32")

    distances, indices = index.search(
        query_embedding,
        top_k
    )

    dense_results = []

    for i in indices[0]:
        if i < len(chunks):
            dense_results.append(
                (
                    chunks[i],
                    metadata[i]
                )
            )

   
    tokenized_query = query.lower().split()

    bm25_scores = bm25.get_scores(
        tokenized_query
    )

    sparse_indices = np.argsort(
        bm25_scores
    )[::-1][:top_k]

    sparse_results = []

    for i in sparse_indices:
        if i < len(chunks):
            sparse_results.append(
                (
                    chunks[i],
                    metadata[i]
                )
            )

   
    combined_results = (
        dense_results +
        sparse_results
    )

    unique_results = []
    seen = set()

    for chunk, meta in combined_results:

        key = (
            chunk +
            str(meta)
        )

        if key not in seen:
            seen.add(key)
            unique_results.append(
                (
                    chunk,
                    meta
                )
            )

   
    pairs = [
        (query, chunk)
        for chunk, meta
        in unique_results
    ]

    scores = reranker.predict(
        pairs
    )

    scored_results = []

    for score, (
            chunk,
            meta
    ) in zip(
        scores,
        unique_results
    ):

        scored_results.append(
            (
                score,
                chunk,
                meta
            )
        )

    scored_results.sort(
        reverse=True,
        key=lambda x: x[0]
    )

    final_results = []

    for score, chunk, meta in scored_results[
        :top_k
    ]:
        final_results.append(
            (
                chunk,
                meta
            )
        )

    return final_results