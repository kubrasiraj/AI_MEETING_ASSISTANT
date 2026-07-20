"""
AI Meeting Assistant — Streamlit Frontend
------------------------------------------
This file is ONLY a UI layer. It imports and reuses the existing backend
exactly as-is (transcription, LLM, summarization, RAG, chat, YouTube
download). No backend logic is modified, renamed, or duplicated here.

Backend modules reused directly:
  - transcription.whisper_model.transcribe_audio
  - model.llm.createllm
  - summarization.summary.generate_summary
  - summarization.action_items.extract_action_items
  - summarization.key_decisions.extract_key_decisions
  - rag.rag_pipeline.initialize_rag
  - youtube_download.downloader.download_audio
  - chat.chat.ask_question

These are the same functions orchestrated by pipeline/meeting_pipeline.py.
They're called individually here (instead of only via process_meeting)
so the UI can show real, per-step progress instead of a single opaque
spinner — no backend behavior changes either way.
"""

import os
import tempfile
import traceback

import streamlit as st

from transcription.whisper_model import transcribe_audio
from model.llm import createllm
from summarization.summary import generate_summary
from summarization.action_items import extract_action_items
from summarization.key_decisions import extract_key_decisions
from rag.rag_pipeline import initialize_rag
from youtube_download.downloader import download_audio
from chat.chat import ask_question


# ─────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Meeting Assistant",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ─────────────────────────────────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    #MainMenu, footer, header {visibility: hidden;}

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    /* Hero */
    .hero {
        text-align: center;
        padding: 2.5rem 1rem 2rem 1rem;
        background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 50%, #EC4899 100%);
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(99, 102, 241, 0.25);
    }
    .hero h1 {
        color: white;
        font-size: 2.4rem;
        font-weight: 800;
        margin-bottom: 0.4rem;
    }
    .hero p {
        color: rgba(255,255,255,0.9);
        font-size: 1.05rem;
        font-weight: 400;
        max-width: 600px;
        margin: 0 auto;
    }

    /* Cards */
    .card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 2px 12px rgba(0,0,0,0.06);
        border: 1px solid #F0F0F5;
        margin-bottom: 1rem;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #FAFAFF;
        border-right: 1px solid #EEEEF5;
    }
    .sidebar-logo {
        font-size: 2.2rem;
        text-align: center;
        margin-bottom: -0.5rem;
    }
    .sidebar-title {
        text-align: center;
        font-weight: 800;
        font-size: 1.2rem;
        color: #312E81;
        margin-bottom: 0.2rem;
    }
    .sidebar-desc {
        text-align: center;
        color: #6B7280;
        font-size: 0.85rem;
        margin-bottom: 1.5rem;
    }

    /* Buttons */
    div.stButton > button {
        background: linear-gradient(135deg, #6366F1, #8B5CF6);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.7rem 2rem;
        font-weight: 700;
        font-size: 1rem;
        box-shadow: 0 4px 14px rgba(99, 102, 241, 0.35);
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 18px rgba(99, 102, 241, 0.45);
        color: white;
    }
    div.stDownloadButton > button {
        border-radius: 10px;
        font-weight: 600;
        border: 1px solid #E0E0EF;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 8px 18px;
        font-weight: 600;
        background: #F5F5FA;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366F1, #8B5CF6) !important;
        color: white !important;
    }

    /* Chat bubbles */
    .chat-user {
        background: #EEF2FF;
        border-radius: 14px 14px 2px 14px;
        padding: 0.7rem 1rem;
        margin: 0.4rem 0;
        color: #312E81;
    }
    .chat-assistant {
        background: #F5F3FF;
        border-radius: 14px 14px 14px 2px;
        padding: 0.7rem 1rem;
        margin: 0.4rem 0;
        color: #4C1D95;
    }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────────────────
if "results" not in st.session_state:
    st.session_state.results = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ─────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-logo">🎙️</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-title">AI Meeting Assistant</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sidebar-desc">Turn recordings into transcripts, '
        'summaries, action items & decisions — powered by Whisper, '
        'Groq Llama 3.1 and RAG.</div>',
        unsafe_allow_html=True,
    )

    st.markdown("##### Choose Input Source")
    input_source = st.radio(
        "Input source",
        ["Upload Audio", "YouTube URL"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    if not os.getenv("GROQ_API_KEY"):
        st.warning("⚠️ `GROQ_API_KEY` not found in your `.env` file. "
                    "The app will not be able to reach the LLM until it's set.")
    else:
        st.success("✅ Groq API key detected")


# ─────────────────────────────────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🎙️ AI Meeting Assistant</h1>
    <p>Transform meeting recordings into actionable insights using Generative AI.</p>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────
# INPUT SECTION
# ─────────────────────────────────────────────────────────────────────────
audio_path_to_process = None
youtube_url = None

st.markdown('<div class="card">', unsafe_allow_html=True)

if input_source == "Upload Audio":
    st.markdown("#### 📁 Upload your meeting recording")
    uploaded_file = st.file_uploader(
        "Supported formats: mp3, wav, m4a",
        type=["mp3", "wav", "m4a"],
        label_visibility="visible",
    )
    if uploaded_file is not None:
        suffix = os.path.splitext(uploaded_file.name)[1]
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
        tmp.write(uploaded_file.read())
        tmp.close()
        audio_path_to_process = tmp.name
        st.audio(uploaded_file)

else:
    st.markdown("#### 🎥 Paste a YouTube meeting link")
    youtube_url = st.text_input(
        "YouTube URL",
        placeholder="https://www.youtube.com/watch?v=...",
        label_visibility="collapsed",
    )
    if youtube_url:
        st.video(youtube_url)

st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────
# PROCESS BUTTON
# ─────────────────────────────────────────────────────────────────────────
_, center_col, _ = st.columns([1, 1, 1])
with center_col:
    analyze_clicked = st.button("✨ Analyze Meeting", use_container_width=True)


def run_pipeline(audio_path: str, status) -> dict:
    """
    Runs the exact same steps as pipeline.meeting_pipeline.process_meeting,
    calling the same backend functions directly so the UI can surface
    real progress for each stage.
    """
    status.update(label="Transcribing audio...", state="running")
    transcript = transcribe_audio(audio_path)
    if isinstance(transcript, str) and transcript.startswith("Error:"):
        raise RuntimeError(transcript)

    status.update(label="Loading language model...", state="running")
    llm = createllm()

    status.update(label="Generating meeting summary...", state="running")
    summary = generate_summary(transcript, llm)

    status.update(label="Extracting action items...", state="running")
    actions = extract_action_items(transcript, llm)

    status.update(label="Extracting key decisions...", state="running")
    decisions = extract_key_decisions(transcript, llm)

    status.update(label="Preparing knowledge base...", state="running")
    retriever = initialize_rag(transcript)

    status.update(label="Ready.", state="complete")

    return {
        "transcript": transcript,
        "summary": summary,
        "actions": actions,
        "decisions": decisions,
        "retriever": retriever,
        "llm": llm,
    }


if analyze_clicked:
    if input_source == "Upload Audio" and not audio_path_to_process:
        st.warning("⚠️ Please upload an audio file first.")
    elif input_source == "YouTube URL" and not youtube_url:
        st.warning("⚠️ Please paste a YouTube URL first.")
    else:
        try:
            with st.status("Starting analysis...", expanded=True) as status:
                final_audio_path = audio_path_to_process

                if input_source == "YouTube URL":
                    status.update(label="Downloading audio...", state="running")
                    final_audio_path = download_audio(youtube_url)

                results = run_pipeline(final_audio_path, status)
                st.session_state.results = results
                st.session_state.chat_history = []

            st.success("✅ Meeting analyzed successfully!")
        except Exception as e:
            st.error(f"❌ Something went wrong while processing the meeting: {e}")
            with st.expander("Show technical details"):
                st.code(traceback.format_exc())


# ─────────────────────────────────────────────────────────────────────────
# RESULTS
# ─────────────────────────────────────────────────────────────────────────
if st.session_state.results:
    results = st.session_state.results

    st.markdown("### 📊 Overview")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Transcript words", len(results["transcript"].split()))
    m2.metric("Action items", max(results["actions"].count("\n-"), results["actions"].count("- ")))
    m3.metric("Key decisions", max(results["decisions"].count("\n-"), results["decisions"].count("- ")))
    m4.metric("Status", "Ready ✅")

    st.markdown("### 📁 Results")
    tab_transcript, tab_summary, tab_actions, tab_decisions, tab_chat = st.tabs(
        ["📝 Transcript", "📄 Summary", "✅ Action Items", "📌 Key Decisions", "💬 Chat with Meeting"]
    )

    with tab_transcript:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write(results["transcript"])
        st.markdown('</div>', unsafe_allow_html=True)
        st.download_button(
            "⬇️ Download Transcript (.txt)",
            data=results["transcript"],
            file_name="transcript.txt",
            mime="text/plain",
        )

    with tab_summary:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(results["summary"])
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_actions:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(results["actions"])
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_decisions:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(results["decisions"])
        st.markdown('</div>', unsafe_allow_html=True)

    report = (
        "MEETING REPORT\n"
        "===============\n\n"
        "SUMMARY\n-------\n" + results["summary"] + "\n\n"
        "ACTION ITEMS\n------------\n" + results["actions"] + "\n\n"
        "KEY DECISIONS\n-------------\n" + results["decisions"] + "\n"
    )
    st.download_button(
        "⬇️ Download Meeting Report (.txt)",
        data=report,
        file_name="meeting_report.txt",
        mime="text/plain",
    )

    with tab_chat:
        st.markdown("#### 💬 Ask anything about this meeting")

        for msg in st.session_state.chat_history:
            css_class = "chat-user" if msg["role"] == "user" else "chat-assistant"
            label = "🧑 You" if msg["role"] == "user" else "🤖 Assistant"
            st.markdown(
                f'<div class="{css_class}"><b>{label}:</b><br>{msg["content"]}</div>',
                unsafe_allow_html=True,
            )

        question = st.chat_input("Ask a question about the meeting...")
        if question:
            st.session_state.chat_history.append({"role": "user", "content": question})
            try:
                with st.spinner("Thinking..."):
                    answer = ask_question(
                        question,
                        results["retriever"],
                        results["llm"],
                    )
            except Exception as e:
                answer = f"❌ Error while answering: {e}"

            st.session_state.chat_history.append({"role": "assistant", "content": answer})
            st.rerun()
else:
    st.info("👆 Upload a recording or paste a YouTube link, then click **Analyze Meeting** to get started.")