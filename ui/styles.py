"""
Design tokens + global CSS for the AI Meeting Assistant frontend.

This file is pure presentation. It does not import or touch anything
from the backend (transcription, model, summarization, rag, chat).
"""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap');

:root {
    --bg-base-top: #0A0E17;
    --bg-base-bottom: #10131F;
    --surface: rgba(255,255,255,0.035);
    --surface-strong: rgba(255,255,255,0.06);
    --border: rgba(255,255,255,0.09);
    --border-strong: rgba(255,255,255,0.16);
    --text-primary: #EDEEF5;
    --text-secondary: #9AA1B2;
    --text-muted: #6B7280;

    --brand-a: #7C6AF5;
    --brand-b: #4F8CFF;

    --summary-accent: #63B3FF;
    --summary-bg: rgba(99,179,255,0.08);
    --summary-border: rgba(99,179,255,0.25);

    --action-accent: #34D399;
    --action-bg: rgba(52,211,153,0.08);
    --action-border: rgba(52,211,153,0.25);

    --decision-accent: #A78BFA;
    --decision-bg: rgba(167,139,250,0.08);
    --decision-border: rgba(167,139,250,0.25);

    --font-display: 'Space Grotesk', sans-serif;
    --font-body: 'Inter', sans-serif;
    --font-mono: 'JetBrains Mono', monospace;
}

/* ---------- Base app shell ---------- */
.stApp {
    background: radial-gradient(circle at 15% 0%, #161B2C 0%, transparent 45%),
                radial-gradient(circle at 85% 10%, #1A1430 0%, transparent 40%),
                linear-gradient(180deg, var(--bg-base-top) 0%, var(--bg-base-bottom) 100%);
    font-family: var(--font-body);
    color: var(--text-primary);
}

#MainMenu, footer, header {visibility: hidden;}

.block-container {
    padding-top: 1.6rem;
    padding-bottom: 3rem;
    max-width: 1180px;
}

h1, h2, h3, h4 {
    font-family: var(--font-display);
    letter-spacing: -0.01em;
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D1120 0%, #0A0E17 100%);
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}
.brand-mark {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 0.3rem;
}
.brand-icon {
    width: 38px; height: 38px;
    border-radius: 11px;
    background: linear-gradient(135deg, var(--brand-a), var(--brand-b));
    display: flex; align-items: center; justify-content: center;
    font-size: 1.15rem;
    box-shadow: 0 4px 18px rgba(124,106,245,0.35);
    flex-shrink: 0;
}
.brand-name {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: 1.05rem;
    color: var(--text-primary);
    line-height: 1.15;
}
.brand-sub {
    color: var(--text-secondary);
    font-size: 0.82rem;
    line-height: 1.5;
    margin: 0.6rem 0 1.4rem 0;
}
.sidebar-divider {
    border: none;
    border-top: 1px solid var(--border);
    margin: 1.1rem 0;
}
.sidebar-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 0.5rem;
}
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.45rem 0.75rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 500;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text-secondary);
}
.status-pill.ok { color: #34D399; border-color: rgba(52,211,153,0.3); background: rgba(52,211,153,0.08); }
.status-pill.warn { color: #FBBF24; border-color: rgba(251,191,36,0.3); background: rgba(251,191,36,0.08); }

/* ---------- Hero ---------- */
.hero {
    position: relative;
    text-align: center;
    padding: 3rem 1.5rem 2.6rem 1.5rem;
    border-radius: 24px;
    margin-bottom: 2rem;
    overflow: hidden;
    background: linear-gradient(135deg, rgba(124,106,245,0.16), rgba(79,140,255,0.10));
    border: 1px solid var(--border);
}
.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    background: radial-gradient(circle at 50% -20%, rgba(124,106,245,0.35), transparent 60%);
    pointer-events: none;
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--brand-b);
    background: rgba(79,140,255,0.1);
    border: 1px solid rgba(79,140,255,0.25);
    padding: 0.35rem 0.9rem;
    border-radius: 999px;
    margin-bottom: 1.1rem;
    position: relative;
    z-index: 1;
}
.hero h1 {
    font-size: 2.6rem;
    font-weight: 700;
    color: var(--text-primary);
    margin: 0 0 0.7rem 0;
    position: relative;
    z-index: 1;
}
.hero p {
    color: var(--text-secondary);
    font-size: 1.05rem;
    max-width: 560px;
    margin: 0 auto;
    position: relative;
    z-index: 1;
    line-height: 1.6;
}

/* Waveform signature */
.waveform {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
    height: 34px;
    margin: 1.3rem 0 0.2rem 0;
    position: relative;
    z-index: 1;
}
.waveform span {
    display: block;
    width: 4px;
    border-radius: 3px;
    background: linear-gradient(180deg, var(--brand-a), var(--brand-b));
    animation: wave 1.4s ease-in-out infinite;
    opacity: 0.85;
}
.waveform span:nth-child(1) { height: 10px; animation-delay: 0s; }
.waveform span:nth-child(2) { height: 22px; animation-delay: 0.1s; }
.waveform span:nth-child(3) { height: 32px; animation-delay: 0.2s; }
.waveform span:nth-child(4) { height: 18px; animation-delay: 0.3s; }
.waveform span:nth-child(5) { height: 26px; animation-delay: 0.4s; }
.waveform span:nth-child(6) { height: 14px; animation-delay: 0.5s; }
.waveform span:nth-child(7) { height: 24px; animation-delay: 0.6s; }
.waveform span:nth-child(8) { height: 12px; animation-delay: 0.7s; }
@keyframes wave {
    0%, 100% { transform: scaleY(0.4); opacity: 0.55; }
    50% { transform: scaleY(1); opacity: 1; }
}
@media (prefers-reduced-motion: reduce) {
    .waveform span { animation: none; transform: scaleY(0.75); }
}

/* ---------- Glass cards (generic) ---------- */
.glass-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 1.6rem;
    backdrop-filter: blur(14px);
    box-shadow: 0 8px 30px rgba(0,0,0,0.25);
    margin-bottom: 1.1rem;
    animation: fade-in-up 0.45s ease backwards;
}
@keyframes fade-in-up {
    from { opacity: 0; transform: translateY(8px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ---------- Metric cards ---------- */
.metric-row { display: flex; gap: 0.9rem; margin-bottom: 1.6rem; flex-wrap: wrap; }
.metric-card {
    flex: 1 1 180px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.1rem 1.3rem;
    backdrop-filter: blur(12px);
    transition: border-color 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
    animation: fade-in-up 0.45s ease backwards;
}
.metric-card:hover { border-color: var(--border-strong); transform: translateY(-3px); box-shadow: 0 10px 24px rgba(0,0,0,0.28); }
.metric-card:nth-child(1) { animation-delay: 0.02s; }
.metric-card:nth-child(2) { animation-delay: 0.09s; }
.metric-card:nth-child(3) { animation-delay: 0.16s; }
.metric-card:nth-child(4) { animation-delay: 0.23s; }
.metric-label {
    font-size: 0.75rem;
    color: var(--text-secondary);
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 0.5rem;
}
.metric-value {
    font-family: var(--font-mono);
    font-size: 1.7rem;
    font-weight: 600;
    color: var(--text-primary);
}
.metric-icon { font-size: 1.1rem; margin-bottom: 0.4rem; opacity: 0.9; }

/* ---------- Section cards: summary / action / decision ---------- */
.section-card {
    border-radius: 16px;
    padding: 1.1rem 1.3rem;
    margin-bottom: 0.85rem;
    border: 1px solid;
    backdrop-filter: blur(10px);
    line-height: 1.65;
    font-size: 0.96rem;
    animation: fade-in-up 0.4s ease backwards;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.section-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 22px rgba(0,0,0,0.22);
}
.section-card .card-heading {
    font-family: var(--font-display);
    font-weight: 600;
    font-size: 0.98rem;
    margin-bottom: 0.45rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.summary-card {
    background: var(--summary-bg);
    border-color: var(--summary-border);
    color: #DCEBFF;
}
.summary-card .card-heading { color: var(--summary-accent); }

.action-card {
    background: var(--action-bg);
    border-color: var(--action-border);
    color: #DDFBEE;
    display: flex;
    align-items: flex-start;
    gap: 0.7rem;
}
.action-card .check-icon {
    color: var(--action-accent);
    font-size: 1.1rem;
    line-height: 1.5;
    flex-shrink: 0;
}

.decision-card {
    background: var(--decision-bg);
    border-color: var(--decision-border);
    color: #ECE6FF;
    display: flex;
    align-items: flex-start;
    gap: 0.7rem;
}
.decision-card .pin-icon {
    color: var(--decision-accent);
    font-size: 1.05rem;
    line-height: 1.5;
    flex-shrink: 0;
}

.empty-state {
    text-align: center;
    padding: 2rem 1rem;
    color: var(--text-muted);
    font-size: 0.95rem;
}

/* ---------- Transcript viewer ---------- */
.transcript-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    max-height: 480px;
    overflow-y: auto;
    line-height: 1.75;
    color: #D7D9E3;
    font-size: 0.95rem;
}
.transcript-box::-webkit-scrollbar { width: 8px; }
.transcript-box::-webkit-scrollbar-thumb { background: var(--border-strong); border-radius: 8px; }

/* ---------- Chat ---------- */
.chat-row { display: flex; margin: 0.5rem 0; }
.chat-row.user { justify-content: flex-end; }
.chat-row.assistant { justify-content: flex-start; }
.chat-bubble {
    max-width: 72%;
    padding: 0.75rem 1.05rem;
    border-radius: 16px;
    font-size: 0.94rem;
    line-height: 1.55;
}
.chat-bubble.user {
    background: linear-gradient(135deg, var(--brand-a), var(--brand-b));
    color: #fff;
    border-bottom-right-radius: 4px;
}
.chat-bubble.assistant {
    background: var(--surface-strong);
    border: 1px solid var(--border);
    color: var(--text-primary);
    border-bottom-left-radius: 4px;
}
.chat-label {
    font-size: 0.72rem;
    color: var(--text-muted);
    margin-bottom: 0.2rem;
}

/* ---------- Buttons ---------- */
div.stButton > button {
    background: linear-gradient(135deg, var(--brand-a), var(--brand-b));
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.75rem 1.8rem;
    font-weight: 600;
    font-size: 0.98rem;
    font-family: var(--font-body);
    box-shadow: 0 6px 20px rgba(79,140,255,0.28);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
div.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 26px rgba(79,140,255,0.4);
    color: white;
}
div.stDownloadButton > button {
    background: var(--surface-strong);
    color: var(--text-primary);
    border: 1px solid var(--border-strong);
    border-radius: 10px;
    font-weight: 600;
    padding: 0.6rem 1.2rem;
    transition: border-color 0.15s ease;
}
div.stDownloadButton > button:hover { border-color: var(--brand-b); color: var(--text-primary); }

/* ---------- Tabs ---------- */
.stTabs [data-baseweb="tab-list"] { gap: 6px; border-bottom: 1px solid var(--border); }
.stTabs [data-baseweb="tab"] {
    border-radius: 10px 10px 0 0;
    padding: 10px 20px;
    font-weight: 600;
    color: var(--text-secondary);
    background: transparent;
}
.stTabs [aria-selected="true"] {
    color: var(--text-primary) !important;
    background: var(--surface-strong) !important;
    border-bottom: 2px solid var(--brand-b) !important;
}

/* ---------- Tech badge row (hero) ---------- */
.tech-badge-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.55rem;
    margin-top: 1.4rem;
    position: relative;
    z-index: 1;
}
.tech-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.4rem 0.85rem;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 500;
    color: var(--text-secondary);
    background: rgba(255,255,255,0.05);
    border: 1px solid var(--border);
    backdrop-filter: blur(8px);
    transition: transform 0.15s ease, border-color 0.15s ease, color 0.15s ease;
    animation: badge-in 0.5s ease backwards;
}
.tech-badge:hover {
    transform: translateY(-2px);
    border-color: var(--border-strong);
    color: var(--text-primary);
}
.tech-badge:nth-child(1) { animation-delay: 0.05s; }
.tech-badge:nth-child(2) { animation-delay: 0.12s; }
.tech-badge:nth-child(3) { animation-delay: 0.19s; }
.tech-badge:nth-child(4) { animation-delay: 0.26s; }
.tech-badge:nth-child(5) { animation-delay: 0.33s; }
@keyframes badge-in {
    from { opacity: 0; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ---------- Sidebar status stack ---------- */
.status-stack { display: flex; flex-direction: column; gap: 0.5rem; }
.status-stack .status-pill { width: 100%; box-sizing: border-box; }

/* ---------- Progress checklist (loading experience) ---------- */
.progress-checklist {
    display: flex;
    flex-direction: column;
    gap: 0.15rem;
    padding: 1.1rem 1.2rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 18px;
    backdrop-filter: blur(14px);
    box-shadow: 0 8px 30px rgba(0,0,0,0.25);
    margin-bottom: 1.1rem;
}
.progress-step {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.5rem 0.2rem;
    border-radius: 10px;
    transition: background 0.25s ease, opacity 0.25s ease;
}
.progress-step .step-marker {
    flex-shrink: 0;
    width: 26px; height: 26px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.85rem;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text-muted);
}
.progress-step .step-label {
    font-size: 0.92rem;
    color: var(--text-muted);
    font-weight: 500;
}
.progress-step.done { opacity: 0.85; }
.progress-step.done .step-marker {
    background: rgba(52,211,153,0.12);
    border-color: rgba(52,211,153,0.35);
    color: #34D399;
}
.progress-step.done .step-label { color: var(--text-secondary); text-decoration: line-through; text-decoration-color: rgba(154,161,178,0.35); }
.progress-step.active {
    background: rgba(79,140,255,0.08);
}
.progress-step.active .step-marker {
    background: linear-gradient(135deg, var(--brand-a), var(--brand-b));
    border-color: transparent;
    color: #fff;
    animation: pulse-marker 1.1s ease-in-out infinite;
}
.progress-step.active .step-label { color: var(--text-primary); font-weight: 600; }
@keyframes pulse-marker {
    0%, 100% { box-shadow: 0 0 0 0 rgba(79,140,255,0.45); }
    50% { box-shadow: 0 0 0 6px rgba(79,140,255,0); }
}
.progress-step.pending { opacity: 0.55; }

/* ---------- Upload card ---------- */
.upload-card {
    border: 1.5px dashed var(--border-strong);
    border-radius: 20px;
    padding: 1.8rem;
    background: var(--surface);
    text-align: center;
    margin-bottom: 1.2rem;
}
.upload-card h4 { margin: 0 0 0.3rem 0; font-size: 1.05rem; }
.upload-card p { color: var(--text-secondary); font-size: 0.88rem; margin: 0; }

/* Misc text helpers */
.section-title {
    font-family: var(--font-display);
    font-weight: 600;
    font-size: 1.25rem;
    margin: 0.4rem 0 1rem 0;
    color: var(--text-primary);
}
.dim-caption { color: var(--text-muted); font-size: 0.85rem; margin-top: -0.6rem; margin-bottom: 1rem; }
</style>
"""


def inject_css(st):
    """Inject the global stylesheet into a Streamlit app."""
    st.markdown(CSS, unsafe_allow_html=True)
