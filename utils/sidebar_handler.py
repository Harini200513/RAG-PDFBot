"""
Sidebar Section Module
----------------------

Handles all components within the sidebar such as:
- Model selector
- File uploader and submission
- Model provider reprocessing logic
- Utility actions like reset, clear chat, and undo
"""

import streamlit as st

from utils.config import MODEL_OPTIONS
from utils.vectorstore_handler import get_or_create_vectorstore


def render_model_selector():
  """
  Renders the model provider and model selection dropdowns.

  Returns:
  - model_provider (str): Selected model provider
  - model (str): Selected model from the provider
  """
  model_provider = st.selectbox(
    "🔌 Model Provider",
    options=list(MODEL_OPTIONS.keys()),
    index=None,
    placeholder="Select a model provider",
    key="model_provider",
  )

  models = MODEL_OPTIONS.get(model_provider, {}).get("models", [])
  model = st.selectbox(
    "🧠 Select a model",
    options=models,
    index=None,
    placeholder="Select a model",
    disabled=(not model_provider),
    key="model",
  )

  return model_provider.lower() if model_provider else "", model

def render_upload_files_button():
  """
  Renders the PDF file uploader and a submit button.

  Returns:
  - uploaded_files (list): List of uploaded PDF files
  - submitted (bool): True if the user clicked the submit button
  """
  uploaded_files = st.file_uploader(
    "📚 Upload PDFs",
    type=["pdf"],
    accept_multiple_files=True,
    disabled=(not st.session_state.get("model")),
    key=f"uploaded_files_{st.session_state.uploader_key}"
  )

  # Compare file names and sizes to prevent false triggers on reruns
  current_info = [(f.name, f.size) for f in uploaded_files] if uploaded_files else []
  past_info = [(f.name, f.size) for f in st.session_state.get("pdf_files", [])] if st.session_state.get("pdf_files") else []
  if uploaded_files and current_info != past_info:
    st.session_state.update(unsubmitted_files=True)

  submitted = st.button(
    "➡️ Submit",
    type="primary",
    disabled=(not st.session_state.get("model"))
  )

  return uploaded_files, submitted

def sidebar_file_upload(model_provider):
  """
  Handles file upload logic. Submits uploaded PDFs to vectorstore and updates session state.
  
  Parameters:
  - model_provider (str): Selected model provider
  """
  uploaded_files, submitted = render_upload_files_button()

  if submitted:
    if uploaded_files:
      with st.spinner("Processing PDFs..."):
        try:
          vector_store = get_or_create_vectorstore(uploaded_files, model_provider)
        except Exception as e:
          error_msg = str(e)
          if "RESOURCE_EXHAUSTED" in error_msg or "429" in error_msg:
            st.error(
              "⚠️ **API Quota Exceeded (429 RESOURCE_EXHAUSTED)**\n\n"
              "The Gemini embedding API is out of quota. Please switch the Model Provider to 'Groq' in the sidebar to use local embeddings, or try again later."
            )
          else:
            st.error(f"Error: {error_msg}")
          return

        st.session_state.update(
          vector_store=vector_store,
          pdf_files=uploaded_files,
          unsubmitted_files=False
        )
        st.toast("PDFs processed successfully!", icon="✅")
    else:
      if st.session_state.get("vector_store") is not None:
        try:
          st.session_state.vector_store.delete_collection()
        except Exception:
          pass
      st.session_state.update(
        vector_store=None,
        pdf_files=[],
        unsubmitted_files=False,
        pdf_stats=None
      )
      st.warning("No files uploaded. Cleared previous documents.")

  return uploaded_files, submitted


def sidebar_provider_change_check(model_provider, model):
  """
  Checks if the model provider was changed and reprocesses PDFs if needed.

  Parameters:
  - model_provider (str): Current model provider
  - model (str): Selected model from the provider
  """
  if model_provider != st.session_state.get("last_provider") and model:
    if st.session_state.get("pdf_files"):
      with st.spinner(f"Reprocessing PDFs with {model_provider}..."):
        try:
          vector_store = get_or_create_vectorstore(st.session_state.get("pdf_files"), model_provider)
        except Exception as e:
          error_msg = str(e)
          if "RESOURCE_EXHAUSTED" in error_msg or "429" in error_msg:
            st.error(
              "⚠️ **API Quota Exceeded (429 RESOURCE_EXHAUSTED)**\n\n"
              "Reprocessing failed because the embedding API is out of quota. Please switch the Model Provider to 'Groq' in the sidebar or try again later."
            )
          else:
            st.error(f"Error: {error_msg}")
          return

        st.session_state.update(
          vector_store=vector_store,
          last_provider=model_provider
        )
        st.toast("PDFs reprocessed successfully!", icon="🔁")
    else:
      st.session_state.update(last_provider=model_provider)

def sidebar_utilities():
  """
  Displays reset, clear, and undo options in an expander for user convenience.
  """
  with st.expander("🛠️ Utilities", expanded=False):
    if st.button("🔄 Reset Application", type="secondary", use_container_width=True):
      if st.session_state.get("vector_store") is not None:
        try:
          st.session_state.vector_store.delete_collection()
        except Exception:
          pass
      import shutil
      import os
      if os.path.exists("./data"):
        try:
          shutil.rmtree("./data")
        except Exception:
          pass
      st.session_state.clear()
      st.session_state["model_provider"] = None
      st.rerun()

    if st.button("🧹 Clear Chat & Files", type="secondary", use_container_width=True):
      if st.session_state.get("vector_store") is not None:
        try:
          st.session_state.vector_store.delete_collection()
        except Exception:
          pass
      import shutil
      import os
      if os.path.exists("./data"):
        try:
          shutil.rmtree("./data")
        except Exception:
          pass
      st.session_state.chat_history = []
      st.session_state.update(pdf_files=[], vector_store=None, pdf_stats=None)
      st.session_state.uploader_key += 1
      st.toast("Chat and PDF cleared.", icon="🧼")
      st.rerun()

    if st.button("↩️ Undo Last Message", type="secondary", use_container_width=True) and st.session_state.get("chat_history"):
      st.session_state.chat_history.pop()
      st.toast("Last message removed.", icon="↩️")
      st.rerun()
