
import ollama
import chromadb
import hashlib

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"}
)


def generate_embedding(text):
    result = ollama.embed(
        model="nomic-embed-text",
        input=text
    )
    return result.embeddings[0]


def store_chunks(chunks, document_name, session_id):

    # Delete only this session's older copy
    collection.delete(
        where={
            "$and": [
                {"source": document_name},
                {"session_id": session_id}
            ]
        }
    )

    document_id = hashlib.sha256(
        f"{session_id}_{document_name}".encode()
    ).hexdigest()[:16]

    ids = []
    embeddings = []
    metadatas = []

    for index, chunk in enumerate(chunks):

        ids.append(f"{document_id}_{index}")
        embeddings.append(generate_embedding(chunk))

        metadatas.append({
            "source": document_name,
            "chunk_number": index + 1,
            "session_id": session_id
        })

    if ids:
        collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )

    return len(ids)



def search_documents(question, session_id, top_k=5):

    # Get documents belonging to this session
    session_documents = collection.get(
        where={"session_id": session_id},
        include=["metadatas"]
    )

    available_count = len(session_documents["ids"])

    if available_count == 0:
        return []

    query_embedding = generate_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, available_count),
        where={"session_id": session_id}
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    matches = []

    for document, metadata in zip(documents, metadatas):

        matches.append({
            "text": document,
            "source": metadata["source"],
            "chunk_number": metadata["chunk_number"]
        })

    return matches
