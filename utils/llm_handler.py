from utils.config import GOOGLE_API_KEY, GROQ_API_KEY

from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq


def get_llm_chain(model_provider, model, vectorstore):
  """
  Builds and returns a LangChain RAG (Retrieval-Augmented Generation) chain.

  Parameters:
  - model_provider (str): The provider for the LLM ("groq" or "gemini").
  - model (str): The specific model name (e.g. "gemini-2.0-flash", "llama-3.1-8b-instant").
  - vectorstore (VectorStore): A Chroma vectorstore object for document retrieval.

  Returns:
  - A LangChain retrieval chain object that takes user input, retrieves relevant
    context from vectorstore, and generates a response using the selected LLM.
  """
  # Define custom formatting for documents in the context to include source and page metadata
  document_prompt = PromptTemplate(
    input_variables=["page_content", "source", "page"],
    template="[Source: {source}, Page: {page}]\n{page_content}"
  )

  # Fetch document metadata statistics from Streamlit session state if available
  import streamlit as st
  pdf_stats = st.session_state.get("pdf_stats")
  stats_context = ""
  if pdf_stats:
    stats_context = "Uploaded documents info:\n"
    for filename, stat in pdf_stats.items():
      stats_context += f"- File '{filename}' has a total of {stat['total_pages']} pages (text extracted from {stat['extractable_pages']} pages).\n"

  # Define prompt template instructing LLM to refer to source/page metadata
  system_prompt = (
    "Answer the question as detailed as possible using the context below. You must reference the source file name and page number(s) in your answer when answering. "
    "If the answer is not in the context, say 'I don't know.'\n\n"
  )
  if stats_context:
    system_prompt += f"{stats_context}\n"

  prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "Context:\n{context}\n\n\nQuestion:\n{input}")
  ])

  if not model:
    return None

  # Initialize LLM instance based on provider
  if model_provider == "groq":
    llm = ChatGroq(model=model, api_key=GROQ_API_KEY)
  elif model_provider == "gemini":
    llm = ChatGoogleGenerativeAI(model=model, api_key=GOOGLE_API_KEY)
  else:
    return None

  # Convert vectorstore into a retriever, pulling top 5 relevant chunks for better context accuracy
  retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

  # Build the full RAG chain: retrieval + prompt + LLM
  chain = create_retrieval_chain(
    retriever,
    create_stuff_documents_chain(llm, prompt=prompt, document_prompt=document_prompt)
  )

  return chain

