from pypdf import PdfReader

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def get_pdf_documents(uploaded_files):
  """
  Extracts text page-by-page from uploaded PDF files and returns LangChain Document objects.
  Also calculates and returns a dictionary with file statistics (total pages and empty/scanned pages).
  """
  documents = []
  stats = {}
  
  for file in uploaded_files:
    try:
      try:
        file.seek(0)
      except Exception:
        pass
      reader = PdfReader(file)
      total_pages = len(reader.pages)
      extractable_pages = 0
      
      for page_num, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        if text.strip():
          extractable_pages += 1
          documents.append(Document(
            page_content=text,
            metadata={
              "source": file.name,
              "page": page_num + 1,
              "total_pages": total_pages
            }
          ))
      
      stats[file.name] = {
        "total_pages": total_pages,
        "extractable_pages": extractable_pages
      }
    except Exception as e:
      raise ValueError(
        f"Could not read PDF file '{file.name}'. The file might be corrupted, password-protected, "
        f"or not a valid PDF document. Details: {str(e)}"
      )
      
  return documents, stats

def get_text_chunks(documents):
  """
  Splits document objects into smaller overlapping chunks, preserving metadata.
  """
  splitter = RecursiveCharacterTextSplitter(chunk_size=5000, chunk_overlap=500)
  return splitter.split_documents(documents)

