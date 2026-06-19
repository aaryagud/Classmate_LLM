import streamlit as st
import fitz
import pandas as pd
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer
from transformers import pipeline

# ==========================================
# LOAD MODELS (CACHE)
# ==========================================
@st.cache_resource
def load_models():
    generator = pipeline("text2text-generation", model="google/flan-t5-base", device=-1)
    embedder = SentenceTransformer('all-MiniLM-L6-v2')
    return generator, embedder

generator, embedder = load_models()

# ==========================================
# FUNCTIONS
# ==========================================
def extract_pdf(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    return " ".join([p.get_text() for p in doc])

def extract_csv(file):
    df = pd.read_csv(file).fillna("")
    rows = df.astype(str).apply(lambda x: " | ".join(x[x != ""]), axis=1)
    return " ".join(rows.tolist())

# 🔥 Faster chunking
def split_text(text, chunk_size=250):
    words = text.split()
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]

# 🔥 FLAN-T5 Summarization
def flan_summarize(text):
    prompt = f"""
Summarize the following text clearly and concisely:

{text}
"""
    result = generator(
        prompt,
        max_length=150,
        min_length=40,
        do_sample=False
    )
    return result[0]["generated_text"]

# 🔥 Fast summary (no recursion)
def summarize_text(text):
    chunks = split_text(text)
    summaries = [flan_summarize(chunk) for chunk in chunks]
    return " ".join(summaries)

def bullet_summary(text):
    prompt = f"""
Give exactly 5 bullet points:

{text}
"""
    return generator(prompt, max_length=200)[0]["generated_text"]

def generate_questions(text):
    prompt = f"""
Generate 5 important questions:

{text}
"""
    return generator(prompt, max_length=200)[0]["generated_text"]

def build_index(chunks):
    embeddings = embedder.encode(chunks, batch_size=32)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))
    return index

def retrieve(query, index, chunks, k=3):
    q_vec = embedder.encode([query])
    _, idx = index.search(np.array(q_vec), k)
    return [chunks[i] for i in idx[0]]

def answer(query, context_chunks):
    context = " ".join(context_chunks)
    prompt = f"""
Answer the question based on the context below:

Context:
{context}

Question:
{query}
"""
    return generator(prompt, max_length=200)[0]["generated_text"]

# ==========================================
# UI
# ==========================================
st.set_page_config(page_title="CLASSMATE LLM", layout="wide")

st.title("📚 CLASSMATE LLM")
st.write("Upload a PDF or CSV and interact with it")

uploaded_file = st.file_uploader("Upload File", type=["pdf", "csv"])

if uploaded_file:

    if "text" not in st.session_state:
        with st.spinner("Reading document..."):
            if uploaded_file.type == "application/pdf":
                text = extract_pdf(uploaded_file)
            else:
                text = extract_csv(uploaded_file)

            st.session_state.text = text
            st.session_state.chunks = split_text(text)

    text = st.session_state.text
    chunks = st.session_state.chunks

    st.success(f"Document loaded ({len(text.split())} words)")

    # ==========================================
    # SUMMARY
    # ==========================================
    if st.button("Generate Summary"):
        with st.spinner("Summarizing..."):
            summary = summarize_text(text)
            st.session_state.summary = summary

    if "summary" in st.session_state:
        st.subheader("📌 Summary")
        st.write(st.session_state.summary)

        st.subheader("📌 Bullet Points")
        st.write(bullet_summary(st.session_state.summary))

        st.subheader("❓ Questions")
        st.write(generate_questions(st.session_state.summary))

    # ==========================================
    # RAG CHAT
    # ==========================================
    if "index" not in st.session_state:
        with st.spinner("Building search index..."):
            st.session_state.index = build_index(chunks)

    st.subheader("💬 Ask Questions")

    query = st.text_input("Type your question:")

    if query:
        with st.spinner("Thinking..."):
            ctx = retrieve(query, st.session_state.index, chunks)
            response = answer(query, ctx)
            st.write("### Answer")
            st.write(response)