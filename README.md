# 📚 CLASSMATE LLM

An AI-powered document assistant built using **Streamlit**, **FLAN-T5**, **Sentence Transformers**, and **FAISS**. The application allows users to upload PDF or CSV files, generate summaries, extract key points, generate important questions, and interact with documents through a Retrieval-Augmented Generation (RAG) based chatbot.

---

## 🚀 Features

### 📄 Document Upload

* Supports PDF and CSV file formats.
* Extracts text from uploaded documents automatically.

### 📝 AI-Powered Summarization

* Generates concise summaries using Google's FLAN-T5 model.
* Processes large documents by splitting them into manageable chunks.

### 📌 Key Point Extraction

* Produces important bullet-point summaries for quick understanding.

### ❓ Question Generation

* Automatically generates important questions from the document content.

### 💬 Document Chat (RAG)

* Ask questions related to the uploaded document.
* Retrieves relevant content using semantic search.
* Generates context-aware answers using FLAN-T5.

---

## 🛠️ Technologies Used

| Technology                | Purpose                              |
| ------------------------- | ------------------------------------ |
| Streamlit                 | Web Application Interface            |
| PyMuPDF (fitz)            | PDF Text Extraction                  |
| Pandas                    | CSV Processing                       |
| Sentence Transformers     | Text Embeddings                      |
| FAISS                     | Vector Similarity Search             |
| Hugging Face Transformers | Language Model Integration           |
| FLAN-T5 Base              | Summarization and Question Answering |
| NumPy                     | Numerical Operations                 |

---

## 🏗️ System Architecture

1. User uploads a PDF or CSV file.
2. Text is extracted from the document.
3. Content is divided into smaller chunks.
4. Sentence Transformer generates embeddings.
5. FAISS creates a vector index for semantic retrieval.
6. FLAN-T5 generates:

   * Summaries
   * Bullet Points
   * Important Questions
   * Answers to User Queries

---

## 📂 Project Structure

```text
CLASSMATE-LLM/
│
├── app.py
├── requirements.txt
├── README.md
└── assets/
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/classmate-llm.git
cd classmate-llm
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Start the Streamlit server:

```bash
streamlit run app.py
```

The application will open in your browser automatically.

---

## 🤖 Model Requirements

This project uses:

* Google FLAN-T5 Base
* all-MiniLM-L6-v2 Sentence Transformer

The models are automatically downloaded from Hugging Face during the first execution and cached locally for future use.

---

## 📊 Use Cases

* Study Material Summarization
* Lecture Notes Analysis
* Research Paper Review
* Assignment Preparation
* Exam Revision
* Educational Question Generation

---

## 🎯 Project Outcome

CLASSMATE LLM simplifies document understanding by combining Large Language Models and Retrieval-Augmented Generation techniques. It helps students quickly summarize academic content, generate revision questions, and obtain accurate answers from uploaded study materials.

---

## 🔮 Future Enhancements

* Support for DOCX and PPT files
* Multi-document search
* Chat history storage
* Advanced citation generation
* Integration with larger local LLMs
* Voice-based interaction

---

## 👨‍💻 Authors

Developed as an academic AI project for intelligent document analysis and student learning assistance.
