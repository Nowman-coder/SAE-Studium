from langchain.embeddings import HuggingFaceEmbeddings
from qdrant_client import QdrantClient

# Initialisation
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
client = QdrantClient(host="localhost", port=6333)

def create_collection(texts, collection_name="pedago"):
    vectors = embeddings.embed_documents(texts)
    client.recreate_collection(
        collection_name=collection_name,
        vectors_config={"size": len(vectors[0]), "distance": "Cosine"}
    )
    client.upsert(
        collection_name=collection_name,
        points=[{"id": i, "vector": vectors[i], "payload": {"text": texts[i]}} for i in range(len(texts))]
    )

def search(query, collection_name="pedago", top_k=3):
    query_vector = embeddings.embed_query(query)
    results = client.search(collection_name=collection_name, query_vector=query_vector, limit=top_k)
    return [(r.payload["text"], r.score) for r in results]
