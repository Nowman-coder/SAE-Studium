from test_scraper import scrape_khanacademy
from vector_store import create_collection
from rag_agent import create_rag_chain, ask_question

# Récupérer les textes depuis le scraper
resources = scrape_khanacademy()
texts = [res['title'] for res in resources]

# Créer / mettre à jour la collection Qdrant
create_collection(texts)

# Créer la chaîne RAG
qa_chain = create_rag_chain()

# Poser une question
query = "Quels sont les meilleurs cours gratuits pour apprendre l'IA ?"
answer = ask_question(query, qa_chain)
print(answer)
