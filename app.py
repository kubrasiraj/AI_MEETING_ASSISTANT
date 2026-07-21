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

Presentation-only logic (styles, cards, parsing) lives in ui/styles.py
and ui/components.py.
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

from ui.styles import inject_css
from ui.components import (
    render_hero,
    render_status_badges,
    render_metrics,
    render_transcript,
    render_summary_cards,
    render_action_cards,
    render_decision_cards,
    render_chat_message,
    render_progress_steps,
)


# ─────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Meeting Assistant",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css(st)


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
    st.markdown(
        '<div class="brand-mark">'
        '<div class="brand-icon">🎙️</div>'
        '<div class="brand-name">AI Meeting<br>Assistant</div>'
        '</div>'
        '<div class="brand-sub">'
        'Turn recordings into transcripts, summaries, action items and '
        'decisions — powered by Whisper, Groq Llama 3.1 and RAG.'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-label">Input Source</div>', unsafe_allow_html=True)
    input_source = st.radio(
        "Input source",
        ["Upload Audio", "YouTube URL"],
        label_visibility="collapsed",
    )

    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-label">System Status</div>', unsafe_allow_html=True)

    # Whisper and RAG are local/importable components with no external
    # key requirement, so they're "ready" as long as the packages import
    # cleanly. Groq depends on an API key being present in the environment.
    try:
        import whisper  # noqa: F401
        whisper_ready = True
    except Exception:
        whisper_ready = False

    try:
        import langchain_community.vectorstores  # noqa: F401
        rag_ready = True
    except Exception:
        rag_ready = False

    groq_ready = bool(os.getenv("GROQ_API_KEY"))

    render_status_badges(
        st,
        [
            ("Backend Ready", True),
            ("Whisper Ready", whisper_ready),
            ("Groq Connected", groq_ready),
            ("RAG Ready", rag_ready),
        ],
    )


# ─────────────────────────────────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────────────────────────────────
render_hero(st)


# ─────────────────────────────────────────────────────────────────────────
# INPUT SECTION
# ─────────────────────────────────────────────────────────────────────────
audio_path_to_process = None
youtube_url = None

if input_source == "Upload Audio":
    st.markdown(
        '<div class="upload-card">'
        '<h4>📁 Upload your meeting recording</h4>'
        '<p>Drag and drop, or click below · Supports MP3, WAV, M4A</p>'
        '</div>',
        unsafe_allow_html=True,
    )
    uploaded_file = st.file_uploader(
        "Upload audio",
        type=["mp3", "wav", "m4a"],
        label_visibility="collapsed",
    )
    if uploaded_file is not None:
        suffix = os.path.splitext(uploaded_file.name)[1]
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
        tmp.write(uploaded_file.read())
        tmp.close()
        audio_path_to_process = tmp.name
        st.audio(uploaded_file)

else:
    st.markdown(
        '<div class="upload-card">'
        '<h4>🎥 Paste a YouTube meeting link</h4>'
        '<p>We\'ll download and extract the audio automatically</p>'
        '</div>',
        unsafe_allow_html=True,
    )
    youtube_url = st.text_input(
        "YouTube URL",
        placeholder="https://www.youtube.com/watch?v=...",
        label_visibility="collapsed",
    )
    if youtube_url:
        st.video(youtube_url)


# ─────────────────────────────────────────────────────────────────────────
# PROCESS BUTTON
# ─────────────────────────────────────────────────────────────────────────
_, center_col, _ = st.columns([1, 1, 1])
with center_col:
    analyze_clicked = st.button("✨ Analyze Meeting", use_container_width=True)


def build_progress_steps(is_youtube: bool) -> list[tuple[str, str]]:
    steps = []
    if is_youtube:
        steps.append(("⬇️", "Downloading YouTube audio..."))
    else:
        steps.append(("🎧", "Uploading audio..."))
    steps += [
        ("✍️", "Transcribing audio..."),
        ("📄", "Generating summary..."),
        ("✅", "Extracting action items..."),
        ("📌", "Extracting key decisions..."),
        ("📚", "Building knowledge base..."),
        ("💬", "Preparing chat..."),
        ("🎉", "Done."),
    ]
    return steps


def run_pipeline(audio_path: str, progress_box, steps: list[tuple[str, str]], step_offset: int) -> dict:
    """
    Runs the exact same steps as pipeline.meeting_pipeline.process_meeting,
    calling the same backend functions directly so the UI can surface
    real, animated progress for each stage. No backend logic is changed
    here — this only sequences calls to the existing backend functions.

    `step_offset` accounts for the optional "Downloading YouTube audio"
    step occupying index 0 when the input source is a YouTube URL.
    """
    idx = step_offset  # index of "Transcribing audio..."
    render_progress_steps(progress_box, steps, idx)
    transcript = transcribe_audio(audio_path)
    if isinstance(transcript, str) and transcript.startswith("Error:"):
        raise RuntimeError(transcript)

    llm = createllm()

    idx += 1  # Generating summary
    render_progress_steps(progress_box, steps, idx)
    summary = generate_summary(transcript, llm)

    idx += 1  # Extracting action items
    render_progress_steps(progress_box, steps, idx)
    actions = extract_action_items(transcript, llm)

    idx += 1  # Extracting key decisions
    render_progress_steps(progress_box, steps, idx)
    decisions = extract_key_decisions(transcript, llm)

    idx += 1  # Building knowledge base
    render_progress_steps(progress_box, steps, idx)
    retriever = initialize_rag(transcript)

    idx += 1  # Preparing chat
    render_progress_steps(progress_box, steps, idx)
    # No separate backend call is needed to "prepare chat" — the
    # retriever + llm produced above are exactly what chat.ask_question
    # already expects, so this step is a UI-only pause for parity with
    # the requested step list.

    idx += 1  # Done
    render_progress_steps(progress_box, steps, idx)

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
        is_youtube = input_source == "YouTube URL"
        steps = build_progress_steps(is_youtube)

        progress_box = st.empty()
        render_progress_steps(progress_box, steps, 0)

        try:
            final_audio_path = audio_path_to_process

            if is_youtube:
                final_audio_path = download_audio(youtube_url)

            # Index 0 is always the source-specific first step (upload
            # or YouTube download), so "Transcribing audio..." is
            # always index 1.
            results = run_pipeline(final_audio_path, progress_box, steps, 1)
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

    st.markdown('<div class="section-title">📊 Overview</div>', unsafe_allow_html=True)
    render_metrics(
        st,
        results["transcript"],
        results["summary"],
        results["actions"],
        results["decisions"],
    )

    tab_transcript, tab_summary, tab_actions, tab_decisions, tab_chat = st.tabs(
        ["📄 Transcript", "📝 Summary", "✅ Action Items", "📌 Key Decisions", "🤖 Chat with Meeting"]
    )

    with tab_transcript:
        render_transcript(st, results["transcript"])
        st.download_button(
            "⬇️ Download Transcript",
            data=results["transcript"],
            file_name="transcript.txt",
            mime="text/plain",
        )

    with tab_summary:
        render_summary_cards(st, results["summary"])
        st.download_button(
            "⬇️ Download Summary",
            data=results["summary"],
            file_name="summary.txt",
            mime="text/plain",
        )

    with tab_actions:
        render_action_cards(st, results["actions"])

    with tab_decisions:
        render_decision_cards(st, results["decisions"])

    with tab_chat:
        st.markdown('<div class="section-title">💬 Ask anything about this meeting</div>', unsafe_allow_html=True)

        for msg in st.session_state.chat_history:
            render_chat_message(st, msg["role"], msg["content"])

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

    st.markdown('<div class="section-title">⬇️ Export</div>', unsafe_allow_html=True)
    report = (
        "MEETING REPORT\n"
        "===============\n\n"
        "SUMMARY\n-------\n" + results["summary"] + "\n\n"
        "ACTION ITEMS\n------------\n" + results["actions"] + "\n\n"
        "KEY DECISIONS\n-------------\n" + results["decisions"] + "\n"
    )
    st.download_button(
        "⬇️ Download Full Report",
        data=report,
        file_name="meeting_report.txt",
        mime="text/plain",
        use_container_width=True,
    )
else:
    st.markdown(
        '<div class="glass-card" style="text-align:center;">'
        '<div style="font-size:1.4rem; margin-bottom:0.4rem;">👆</div>'
        '<div style="color:var(--text-secondary);">'
        'Upload a recording or paste a YouTube link, then click '
        '<b style="color:var(--text-primary);">Analyze Meeting</b> to get started.'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )
