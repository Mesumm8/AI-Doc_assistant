# 📚 AI Document Research Assistant

An autonomous research pipeline that transforms dense, multi-page PDF documents into interactive, conversational chat experiences. Built using Python, Streamlit, and the Google Gemini 2.5 Flash model.

## 🚀 System Architecture

The application handles end-to-end context injection and stateful conversation through a three-stage pipeline:
1. **Unstructured Document Ingestion:** Uses `pypdf` to crack open multi-page layout files, loop through individual sheets, and extract raw textual strings into system memory.
2. **Stateful Chat Memory Engine:** Utilizes Streamlit's `session_state` to bypass stateless server refreshes, maintaining a structured message array (`chat_history`) that logs user queries and model interactions.
3. **Full Context Window Injection:** Leverages Gemini's massive native context window to inject the entire extracted document directly into system instructions. This grounds the AI's logic strictly within the document's facts, eliminating hallucinations.

## 🛠️ Tech Stack

* **Frontend UI:** Streamlit (Chat & File components)
* **AI Engine:** Google Gemini API (`gemini-2.5-flash`)
* **PDF Parser:** PyPDF
* **Environment Security:** Python-dotenv