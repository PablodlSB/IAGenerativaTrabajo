import os
import sys
from dotenv import load_dotenv
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import create_retriever_tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_community.vectorstores import FAISS
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.embeddings import FakeEmbeddings  # Evita problemas con Torch

load_dotenv()

def configurar_asistente(chunk_size=800, chunk_overlap=200):
    if not os.path.exists("normativa"):
        os.makedirs("normativa")
        print("Crea la carpeta 'normativa' y pon tus PDFs dentro.")
        return None

    sys.stdout.write("--- Indexando normativa... ")
    sys.stdout.flush()

    loader = PyPDFDirectoryLoader("normativa/")
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    chunks = splitter.split_documents(docs)

    embeddings = FakeEmbeddings(size=1536)
    vector_db = FAISS.from_documents(chunks, embeddings)
    sys.stdout.write("¡Listo! \n")

    retriever = vector_db.as_retriever(search_kwargs={"k": 8})

    tool = create_retriever_tool(
        retriever=retriever,
        name="buscador_normativa",
        description="Consulta para buscar información oficial sobre el ciclo, módulos y horas."
    )
    tools = [tool]

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        temperature=0,
        max_output_tokens=600,
        max_retries=2,
    )

    system_msg = (
        "Eres un asistente versátil y amable. Tu especialidad es ayudar con el Ciclo Formativo "
        "usando la herramienta 'buscador_normativa'. Para preguntas generales, responde cordialmente."
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_msg),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    agent = create_tool_calling_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=False, handle_parsing_errors=True)
    history = ChatMessageHistory()

    return RunnableWithMessageHistory(agent_executor, lambda session_id: history, input_messages_key="input", history_messages_key="chat_history")

def limpiar_respuesta(salida_raw):
    texto = ""
    if isinstance(salida_raw, list):
        for item in salida_raw:
            if isinstance(item, dict) and 'text' in item:
                texto += item['text']
            elif isinstance(item, str):
                texto += item
    else:
        texto = str(salida_raw)
    return texto

def chat_asistente(chunk_size=800, chunk_overlap=200):
    asistente = configurar_asistente(chunk_size, chunk_overlap)
    if not asistente: return

    print("\n" + "=" * 40)
    print("SISTEMA DE CONSULTA EDUCATIVA v2.5")
    print("   Escribe 'salir' para finalizar")
    print("=" * 40 + "\n")

    config = {"configurable": {"session_id": "sesion_docente"}}

    while True:
        usuario = input("Tú: ")
        if usuario.lower() in ["salir", "exit"]: break
        try:
            response = asistente.invoke({"input": usuario}, config=config)
            respuesta_final = limpiar_respuesta(response["output"])
            print(f"Asistente: {respuesta_final}\n")

            # Imprimir páginas de los fragmentos recuperados
            if "context" in response:
                for i, doc in enumerate(response["context"]):
                    print(f"Fragmento {i+1} - Página {doc.metadata.get('page', 'N/A')}:")
                    print(doc.page_content)
                    print("-"*30)

        except Exception as e:
            print(f"Error en la comunicación: {e}")

if __name__ == "__main__":
    # Aquí puedes cambiar los tamaños de chunk para pruebas A/B
    chat_asistente(chunk_size=100, chunk_overlap=0)  # Prueba A
    # chat_asistente(chunk_size=5000, chunk_overlap=500)  # Prueba B