from langchain.llms import HuggingFaceHub
from langchain.chains import RetrievalQA
from langchain.vectorstores import Qdrant
from vector_store import client, embeddings  # reprends les objets existants

def create_rag_chain(collection_name="pedago"):
    # Préparer le retriever à partir de Qdrant
    retriever = Qdrant(client, collection_name=collection_name, embeddings=embeddings).as_retriever()
    
    # Préparer le modèle LLM pour la génération
    llm = HuggingFaceHub(
        repo_id="mistralai/Mistral-7B-Instruct-v0.1",
        model_kwargs={"temperature": 0.3}
    )

    # Créer la chaîne RetrievalQA
    qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    return qa_chain

def ask_question(query, qa_chain):
    return qa_chain.run(query)
