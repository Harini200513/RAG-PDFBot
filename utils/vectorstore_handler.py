import os
import streamlit as st

from utils.config import GOOGLE_API_KEY, MODEL_OPTIONS
from utils.pdf_handler import get_pdf_documents, get_text_chunks

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# Mapping each model provider to its corresponding persistent directory for storing vectorstore data
PERSIST_DIR = {
  key.lower(): f"./data/{key.lower()}_vector_store.chroma"
  for key in MODEL_OPTIONS.keys()
}

def get_embeddings(model_provider):
  """
  Returns the appropriate embedding model based on the selected model provider.

  - For 'groq', returns a HuggingFace MiniLM embedding model.
  - For 'gemini', returns Google's Generative AI embedding model.

  Raises:
    ValueError: If the given provider is not supported.
  """
  if model_provider == "groq":
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L12-v2")
  elif model_provider == "gemini":
    return GoogleGenerativeAIEmbeddings(
      model="models/gemini-embedding-001",
      google_api_key=GOOGLE_API_KEY
    )
  else:
    raise ValueError("Unsupported Model Provider")


def get_or_create_vectorstore(uploaded_files, model_provider):
  """
  Loads an existing Chroma vectorstore from disk if it exists, or creates a new one from uploaded PDFs.

  This function:
  - Extracts raw documents page-by-page from uploaded PDFs.
  - Splits the documents into chunks suitable for embedding.
  - Deletes the existing database collection if present to avoid duplicate or stale embeddings.
  - Creates a new vectorstore from the chunks.

  Args:
    uploaded_files (list): List of uploaded PDF files.
    model_provider (str): Lowercase name of the selected model provider ('groq' or 'gemini').

  Returns:
    Chroma: A Chroma vectorstore containing embedded PDF text chunks.
  """
  # Extract raw documents and page stats from the uploaded PDF files
  documents, stats = get_pdf_documents(uploaded_files)

  if not documents:
    raise ValueError(
      "No readable text could be extracted from the uploaded PDF files. "
      "Please make sure the PDFs are not scanned images, empty, or corrupted."
    )

  # Chunk the documents for embedding (preserving page/file metadata)
  chunks = get_text_chunks(documents)

  # Filter out empty or whitespace-only chunks to prevent Chroma upsert errors
  chunks = [c for c in chunks if c.page_content and c.page_content.strip()]

  if not chunks:
    raise ValueError(
      "No readable text chunks could be generated from the uploaded PDF files. "
      "Please check if the documents contain actual text."
    )

  # Load the appropriate embedding model
  embedding = get_embeddings(model_provider)

  # Define directory path to store or retrieve Chroma DB
  persist_path = PERSIST_DIR[model_provider]

  # If the vectorstore directory exists and is not empty, clear the old collection to avoid duplication
  if os.path.exists(persist_path) and os.listdir(persist_path):
    try:
      vectorstore = Chroma(
        persist_directory=persist_path,
        embedding_function=embedding
      )
      vectorstore.delete_collection()
    except Exception:
      pass

  # Create a new vectorstore from the chunks
  vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    persist_directory=persist_path
  )

  # Store the pdf stats in session state for UI warnings/summaries
  st.session_state["pdf_stats"] = stats

  return vectorstore
