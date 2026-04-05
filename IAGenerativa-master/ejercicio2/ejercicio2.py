from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import FakeEmbeddings


def filtro_candidatos_inteligente():
    # 1. Usamos embeddings falsos (no requieren torch ni API)
    embeddings = FakeEmbeddings(size=1536)

    # 2. Lista de candidatos
    candidatos = [
        "Experto en Python y backend con 5 años de experiencia",
        "Diseñador gráfico especializado en interfaces móviles",
        "Camarero con experiencia sirviendo mesas en restaurante",
        "Desarrollador Java especializado en microservicios",
        "Ingeniero DevOps con experiencia en AWS y despliegues en la nube"
    ]

    # 3. Creamos la base vectorial
    vector_db = FAISS.from_texts(candidatos, embeddings)

    # 4. Oferta de trabajo
    query_vacante = "Buscamos un programador para crear servidores y lógica de negocio"

    # 5. Buscamos los 3 mejores candidatos
    resultados = vector_db.similarity_search_with_score(query_vacante, k=3)

    print("\n--- TOP 3 MEJORES CANDIDATOS ---\n")
    print(f"Vacante: {query_vacante}\n")

    for i, (doc, score) in enumerate(resultados, start=1):
        print(f"{i}. {doc.page_content}")
        print(f"   Score: {score:.4f}")
        print("-" * 50)


if __name__ == "__main__":
    filtro_candidatos_inteligente()