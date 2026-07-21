"""
Reusable presentation components for the AI Meeting Assistant UI.

These functions only render markup from strings already produced by
the backend (summary / actions / decisions / transcript / chat). They
do not call any backend logic themselves.
"""

import re


# ─────────────────────────────────────────────────────────────────────
# Parsing helpers — turn backend text output into card-friendly pieces
# ─────────────────────────────────────────────────────────────────────

def parse_bullets(text: str) -> list[str]:
    """
    Extract individual bullet points from action-items / key-decisions
    style output (lines starting with '-', '*', '•', or numbered like
    '1.'). Falls back to non-empty lines if no bullets are found.
    """
    if not text:
        return []

    lines = text.strip().splitlines()
    bullets = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        # Skip markdown headings like "# Action Items"
        if stripped.startswith("#"):
            continue
        match = re.match(r"^(?:[-*•]|\d+[.)])\s+(.*)", stripped)
        if match:
            bullets.append(match.group(1).strip())

    if bullets:
        return bullets

    # Fallback: no bullet markers found, treat non-empty, non-heading
    # lines as individual items.
    fallback = [
        line.strip() for line in lines
        if line.strip() and not line.strip().startswith("#")
    ]
    return fallback


def parse_summary_sections(text: str) -> list[tuple[str, str]]:
    """
    Split summary text into (heading, content) sections. Handles
    markdown headings ('#', '##'), bold headings ('**Heading**'),
    or falls back to paragraph blocks under a generic heading.
    """
    if not text:
        return []

    heading_pattern = re.compile(
        r"^(?:#{1,3}\s*|\*\*)(.+?)(?:\*\*)?\s*:?\s*$"
    )

    lines = text.strip().splitlines()
    sections = []
    current_heading = None
    current_body = []

    def flush():
        if current_heading is not None or current_body:
            body = "\n".join(current_body).strip()
            if body or current_heading:
                sections.append((current_heading or "Summary", body))

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        match = heading_pattern.match(stripped)
        looks_like_bullet = bool(re.match(r"^[-*•]\s+", stripped)) and not stripped.startswith("**")
        is_heading = bool(match) and len(stripped) < 80 and not looks_like_bullet
        if is_heading:
            flush()
            current_heading = match.group(1).strip().rstrip(":")
            current_body = []
        else:
            current_body.append(stripped)

    flush()

    if sections:
        return sections

    # Fallback: no headings detected, treat whole text as one section.
    return [("Summary", text.strip())]


# ─────────────────────────────────────────────────────────────────────
# Renderers
# ─────────────────────────────────────────────────────────────────────

def render_hero(st):
    st.markdown(
        '<div class="hero">'
        '<div class="hero-eyebrow">✨ AI-Powered Meeting Intelligence</div>'
        '<h1>🎙 AI Meeting Assistant</h1>'
        '<p>Transform meetings into searchable AI insights using Whisper, '
        'Groq Llama 3.1 and Retrieval-Augmented Generation (RAG).</p>'
        '<div class="waveform">'
        '<span></span><span></span><span></span><span></span>'
        '<span></span><span></span><span></span><span></span>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    render_tech_badges(st)


def render_tech_badges(st):
    """Technology badge row shown under the hero subtitle."""
    badges = [
        ("🎙", "Whisper"),
        ("🧠", "Groq Llama 3.1"),
        ("📚", "LangChain"),
        ("⚡", "FAISS"),
        ("🔍", "RAG"),
    ]
    items = "".join(f'<div class="tech-badge">{icon} {label}</div>' for icon, label in badges)
    st.markdown(f'<div class="tech-badge-row">{items}</div>', unsafe_allow_html=True)


def render_status_badges(st, statuses: list[tuple[str, bool]]):
    """
    Renders a stacked column of sidebar status pills.
    `statuses` is a list of (label, is_ready) tuples, e.g.
    [("Backend Ready", True), ("Whisper Ready", True),
     ("Groq Connected", False), ("RAG Ready", True)].
    """
    pills = []
    for label, ok in statuses:
        cls = "ok" if ok else "warn"
        dot = "🟢" if ok else "🟡"
        pills.append(f'<div class="status-pill {cls}">{dot} {label}</div>')
    st.markdown(f'<div class="status-stack">{"".join(pills)}</div>', unsafe_allow_html=True)


def render_progress_steps(container, steps: list[tuple[str, str]], current_index: int):
    """
    Renders the full animated loading checklist into `container`
    (an st.empty() placeholder), highlighting progress.

    `steps` is a list of (icon, label) tuples in order. Steps before
    `current_index` are marked done, the step at `current_index` is
    active (pulsing), and later steps are pending.
    """
    rows = []
    for i, (icon, label) in enumerate(steps):
        if i < current_index:
            state, marker = "done", "✓"
        elif i == current_index:
            state, marker = "active", icon
        else:
            state, marker = "pending", icon
        rows.append(
            f'<div class="progress-step {state}">'
            f'<div class="step-marker">{marker}</div>'
            f'<div class="step-label">{label}</div>'
            f'</div>'
        )
    container.markdown(f'<div class="progress-checklist">{"".join(rows)}</div>', unsafe_allow_html=True)


def render_metrics(st, transcript: str, summary: str, actions: str, decisions: str):
    transcript_words = len(transcript.split()) if transcript else 0
    summary_words = len(summary.split()) if summary else 0
    action_count = len(parse_bullets(actions))
    decision_count = len(parse_bullets(decisions))

    st.markdown(
        f'<div class="metric-row">'
        f'<div class="metric-card">'
        f'<div class="metric-icon">📝</div>'
        f'<div class="metric-label">Transcript Length</div>'
        f'<div class="metric-value">{transcript_words:,} <span style="font-size:0.9rem;color:var(--text-muted);">words</span></div>'
        f'</div>'
        f'<div class="metric-card">'
        f'<div class="metric-icon">📄</div>'
        f'<div class="metric-label">Summary Length</div>'
        f'<div class="metric-value">{summary_words:,} <span style="font-size:0.9rem;color:var(--text-muted);">words</span></div>'
        f'</div>'
        f'<div class="metric-card">'
        f'<div class="metric-icon">✅</div>'
        f'<div class="metric-label">Action Items</div>'
        f'<div class="metric-value">{action_count}</div>'
        f'</div>'
        f'<div class="metric-card">'
        f'<div class="metric-icon">📌</div>'
        f'<div class="metric-label">Key Decisions</div>'
        f'<div class="metric-value">{decision_count}</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_transcript(st, transcript: str):
    safe_text = (transcript or "").replace("\n", "<br>")
    st.markdown(f'<div class="transcript-box">{safe_text}</div>', unsafe_allow_html=True)


def render_summary_cards(st, summary_text: str):
    sections = parse_summary_sections(summary_text)
    if not sections:
        st.markdown('<div class="empty-state">No summary available.</div>', unsafe_allow_html=True)
        return

    for heading, body in sections:
        if not body:
            continue
        body_html = body.replace("\n", "<br>")
        st.markdown(
            f'<div class="section-card summary-card">'
            f'<div class="card-heading">📄 {heading}</div>'
            f'<div>{body_html}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )


def render_action_cards(st, actions_text: str):
    items = parse_bullets(actions_text)
    if not items or items[0].lower().startswith("no action items"):
        st.markdown(
            '<div class="empty-state">✅ No action items were found in this meeting.</div>',
            unsafe_allow_html=True,
        )
        return

    for item in items:
        st.markdown(
            f'<div class="section-card action-card">'
            f'<div class="check-icon">✅</div>'
            f'<div>{item}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )


def render_decision_cards(st, decisions_text: str):
    items = parse_bullets(decisions_text)
    if not items or items[0].lower().startswith("no key decisions"):
        st.markdown(
            '<div class="empty-state">📌 No key decisions were recorded in this meeting.</div>',
            unsafe_allow_html=True,
        )
        return

    for item in items:
        st.markdown(
            f'<div class="section-card decision-card">'
            f'<div class="pin-icon">📌</div>'
            f'<div>{item}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )


def render_chat_message(st, role: str, content: str):
    label = "You" if role == "user" else "Assistant"
    row_class = "user" if role == "user" else "assistant"
    st.markdown(
        f'<div class="chat-row {row_class}">'
        f'<div>'
        f'<div class="chat-label" style="text-align:{"right" if role == "user" else "left"};">{label}</div>'
        f'<div class="chat-bubble {row_class}">{content}</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
