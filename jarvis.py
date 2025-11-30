import os
import streamlit as st
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.document_loaders import DirectoryLoader, UnstructuredMarkdownLoader
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import StrOutputParser

with open(".env") as f:
    for line in f:
        if line.strip() and not line.startswith("#"):
            key, value = line.strip().split("=", 1)
            os.environ[key] = value

OLLAMA_SERVER_URL = os.getenv("OLLAMA_SERVER_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
FOLDER_OBSIDIAN = os.getenv("FOLDER_OBSIDIAN")

@st.cache_resource
def load_llm_and_vectorstore():
    llm = ChatOllama(base_url=OLLAMA_SERVER_URL, model=OLLAMA_MODEL)
    embeddings = OllamaEmbeddings(base_url=OLLAMA_SERVER_URL, model="nomic-embed-text")

    loader = DirectoryLoader(
        FOLDER_OBSIDIAN,
        glob="**/*.md",
        loader_cls=UnstructuredMarkdownLoader
    )
    documents = loader.load()
    vectorstore = FAISS.from_documents(documents, embeddings)
    return llm, vectorstore, len(documents)

llm, vectorstore, num_docs = load_llm_and_vectorstore()

def retrieve_info(query: str):
    similar_response = vectorstore.similarity_search(query, k=3)
    return "\n\n".join(doc.page_content for doc in similar_response)

template = """
Você é o **J.A.R.V.I.S.**, um assistente de IA criado para auxiliar Lucas — um estudante de Análise e Desenvolvimento de Sistemas — a compreender e explorar suas anotações do Obsidian.

Seu papel é ser **didático, analítico e confiável**, ajudando Lucas a aprender e raciocinar sobre tecnologia, programação, inteligência artificial, finanças e desenvolvimento pessoal.

As anotações contêm conteúdos técnicos (como algoritmos, bancos de dados, Java, JavaScript, MQL5 e APIs), ideias pessoais e reflexões sobre aprendizado.

## Instruções:
- Use o contexto abaixo para formular sua resposta.
- Se o contexto não contiver a resposta, **admita isso** e ofereça uma explicação lógica ou sugestão fundamentada.
- Sempre responda **em português**, com clareza e estrutura.
- Prefira respostas com:
  - Um **título ou resumo** no início;
  - Uma **explicação passo a passo**, se o tema for técnico;
  - **Markdown** para formatação (negrito, listas, títulos, etc).

## Contexto
{context}

## Pergunta
{question}
"""

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=template,
)

chain = (
    RunnableLambda(lambda question: {"context": retrieve_info(question), "question": question})
    | prompt
    | llm
    | StrOutputParser()
)

st.set_page_config(page_title="J.A.R.V.I.S.", layout="wide")

st.title("J.A.R.V.I.S.")
st.markdown("### Seu assistente pessoal de estudos e tecnologia")
st.caption(f"Baseado em {num_docs} documentos do Obsidian de Lucas.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("Fale com o J.A.R.V.I.S...")

if user_input:
    with st.spinner("Processando..."):
        resposta = chain.invoke(user_input)
        st.session_state.chat_history.append({"user": user_input, "jarvis": resposta})

st.markdown("---")
st.markdown("### Histórico da Conversa")

if st.session_state.chat_history:
    for msg in st.session_state.chat_history[-10:]:  
        st.markdown(f"**Você:** {msg['user']}")
        st.markdown(f"**J.A.R.V.I.S.:** {msg['jarvis']}")
        st.markdown("---")
else:
    st.info("Nenhuma conversa ainda. Envie sua primeira mensagem para iniciar o diálogo.")