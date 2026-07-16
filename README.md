# 🎙️ AI Meeting Assistant

AI Meeting Assistant is a Retrieval-Augmented Generation (RAG) application that helps users analyze meeting recordings with AI.

The application transcribes audio using Whisper, generates a structured meeting summary, extracts action items and key decisions, and allows users to ask questions about the meeting through a context-aware chat interface.

This project was built as part of my AI Engineering learning journey to gain hands-on experience with speech recognition, Retrieval-Augmented Generation (RAG), prompt engineering, and LLM-based applications.

---

## Features

- 🎤 Upload meeting audio
- 🎥 Process meetings directly from a YouTube URL
- 📝 Automatic speech-to-text transcription using Whisper
- 📄 AI-generated meeting summaries
- ✅ Automatic extraction of action items
- 📌 Identification of key decisions
- 💬 Chat with the meeting transcript using RAG
- 🔍 Semantic search with FAISS vector database
- 🤖 Powered by Groq Llama 3.1 and HuggingFace Embeddings
- 🧩 Modular and scalable project structure

---

## Tech Stack

- Python
- Streamlit
- LangChain
- Groq (Llama 3.1)
- Whisper
- HuggingFace Embeddings
- FAISS
- yt-dlp
- PyDub
- FFmpeg

---

## Project Structure

```text
AI_MEETING_ASSISTANT/

├── audio/
├── chat/
├── model/
├── pipeline/
├── prompts/
├── rag/
├── summarization/
├── transcription/
├── youtube/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## How It Works

1. Upload an audio file or provide a YouTube meeting link.
2. The audio is converted into text using Whisper.
3. The transcript is processed by the LLM to generate:
   - Meeting Summary
   - Action Items
   - Key Decisions
4. The transcript is converted into embeddings and stored in a FAISS vector database.
5. Users can ask questions, and the assistant retrieves relevant context before generating answers.

---

## Installation

Clone the repository

```bash
git clone https://github.com/your-username/AI_MEETING_ASSISTANT.git
```

Move into the project directory

```bash
cd AI_MEETING_ASSISTANT
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API key.

```text
GROQ_API_KEY=your_api_key
```

Run the application

```bash
streamlit run app.py
```

---

## Future Improvements

- Speaker diarization
- Multi-language transcription
- PDF meeting reports
- Conversation memory
- Multiple meeting support
- Cloud storage integration
- Calendar integration

---

## Author

**Kubra Siraj**

Aspiring AI Engineer

Currently learning:

- Generative AI
- Retrieval-Augmented Generation (RAG)
- AI Automation
- Agentic AI
- LangChain