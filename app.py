import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="AI document research assistant", layout="wide")

st.title("📚 AI Document Research Assistant")
st.write("Upload any multi-page PDF document to analyze, summarize, and chat with its contents instantly.")

if api_key:
    st.sidebar.success("🔒 AI Engine Connected")
else:
    st.sidebar.error("⚠️ API Key Missing from .env")

uploaded_file = st.file_uploader(
    label = "Upload your research document (PDF only)",
    type=["pdf"]
)

def extract_pdf_text(file):
    reader = PdfReader(file)
    combined_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            combined_text += text + "\n"
        return combined_text

if uploaded_file is not None:
    # Trigger our extraction engine
    with st.spinner("📖 Reading document pages and loading context into AI memory..."):
        document_text = extract_pdf_text(uploaded_file)
        num_pages = len(PdfReader(uploaded_file).pages)
        
    st.success(f"✅ Successfully ingested {num_pages} pages! Ready for research.")
    
    st.divider()
    
    # 1. Initialize Conversational Memory Cache
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []  # Holds past text logs
        
    # 2. Render Existing Chat Bubbles from Memory
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            
    # 3. Dynamic User Input Prompt Bar
    if user_query := st.chat_input("Ask anything about this document..."):
        
        # Display user's question instantly on screen
        with st.chat_message("user"):
            st.markdown(user_query)
            
        # Append question to our local running memory ledger
        st.session_state.chat_history.append({"role": "user", "content": user_query})
        
        # Call the Gemini AI Engine
        with st.chat_message("assistant"):
            with st.spinner("🧠 Analyzing context windows..."):
                try:
                    client = genai.Client(api_key=api_key)
                    
                    # We inject the ENTIRE document text directly inside the prompt rules!
                    system_instruction = f"""
                    You are an expert autonomous research assistant. Your task is to answer user queries using ONLY the context provided below.
                    If the answer cannot be found or deduced from the context, state clearly that it is not mentioned.
                    
                    DOCUMENT CONTENT CONTEXT:
                    ---
                    {document_text}
                    ---
                    """
                    
                    # Package the chat log history format into a structural template Gemini expects
                    formatted_contents = []
                    for msg in st.session_state.chat_history:
                        formatted_contents.append(f"{msg['role']}: {msg['content']}")
                    
                    # Construct full call payload
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=[system_instruction, "\n".join(formatted_contents)]
                    )
                    
                    # Render the AI's answer on the UI screen
                    st.markdown(response.text)
                    
                    # Append answer to our local running memory ledger
                    st.session_state.chat_history.append({"role": "assistant", "content": response.text})
                    
                except Exception as e:
                    st.error(f"AI Communication Fault: {e}")