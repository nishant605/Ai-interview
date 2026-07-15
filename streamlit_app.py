import streamlit as st
import time
from uuid import uuid4

# ── Page config (must be first) ──────────────────────────────────────────────
st.set_page_config(
    page_title="AI Interview Suite",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

:root {
    --bg-primary:   #0d0d1a;
    --bg-secondary: #13132b;
    --bg-card:      #1a1a35;
    --accent-1:     #7c3aed;
    --accent-2:     #a855f7;
    --accent-glow:  rgba(124,58,237,0.35);
    --text-primary:   #f1f0ff;
    --text-secondary: #9ca3af;
    --border:       rgba(124,58,237,0.28);
    --success:      #10b981;
    --warning:      #f59e0b;
    --danger:       #ef4444;
}

html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; }
.main .block-container { padding: 2rem 2.5rem 3rem; max-width: 1400px; }

[data-testid="stAppViewContainer"] { background: var(--bg-primary); }
[data-testid="stSidebar"]          { background: var(--bg-secondary); border-right: 1px solid var(--border); }
[data-testid="stHeader"]           { background: transparent; }

[data-testid="stSidebar"] .stRadio label        { color: var(--text-primary) !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: var(--text-secondary) !important; }

h1,h2,h3,h4 { color: var(--text-primary) !important; }
p, li, span  { color: var(--text-primary) !important; }
label        { color: var(--text-secondary) !important; }

.ai-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.6rem 2rem;
    margin-bottom: 1.2rem;
    transition: box-shadow .2s, transform .2s;
}
.ai-card:hover { box-shadow: 0 0 24px var(--accent-glow); transform: translateY(-2px); }

.hero {
    background: linear-gradient(135deg, #1a1a35 0%, #2d1b69 50%, #1a1a35 100%);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 2.8rem 2.5rem;
    text-align: center;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: "";
    position: absolute; inset: 0;
    background: radial-gradient(ellipse at 60% 40%, rgba(168,85,247,0.18) 0%, transparent 70%);
    pointer-events: none;
}
.hero h1 { font-size: 2.8rem; font-weight: 800; margin: 0; letter-spacing: -1px; }
.hero p  { font-size: 1.1rem; color: var(--text-secondary) !important; margin-top: .6rem; }
.gradient-text {
    background: linear-gradient(135deg, #a855f7, #7c3aed, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.mod-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.2rem; }
.mod-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.8rem 1.5rem;
    text-align: center;
    transition: all .25s;
}
.mod-card:hover { box-shadow: 0 0 28px var(--accent-glow); transform: translateY(-4px); }
.mod-icon  { font-size: 2.6rem; }
.mod-title { font-weight: 700; font-size: 1.05rem; margin: .7rem 0 .3rem; color: var(--text-primary) !important; }
.mod-desc  { font-size: .85rem; color: var(--text-secondary) !important; line-height: 1.5; }

.stTextInput input, .stTextArea textarea, .stSelectbox select, .stNumberInput input {
    background: #1e1e3f !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: var(--accent-2) !important;
    box-shadow: 0 0 0 2px var(--accent-glow) !important;
}
.stButton > button {
    background: linear-gradient(135deg, var(--accent-1), var(--accent-2)) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: .55rem 1.5rem !important;
    font-weight: 600 !important;
    font-size: .95rem !important;
    transition: opacity .2s, transform .15s !important;
}
.stButton > button:hover { opacity: .88 !important; transform: translateY(-1px) !important; }

.chip {
    display: inline-block;
    background: rgba(124,58,237,0.2);
    border: 1px solid rgba(124,58,237,0.4);
    color: #c4b5fd !important;
    border-radius: 20px;
    padding: 2px 12px;
    font-size: .78rem;
    margin: 2px 3px;
}
.chip.ok   { background: rgba(16,185,129,.18); border-color: rgba(16,185,129,.4); color: #6ee7b7 !important; }
.chip.miss { background: rgba(239,68,68,.15);  border-color: rgba(239,68,68,.35);  color: #fca5a5 !important; }

.score-ring {
    display: flex; align-items: center; justify-content: center; flex-direction: column;
    width: 130px; height: 130px;
    border-radius: 50%;
    border: 5px solid var(--accent-1);
    background: var(--bg-card);
    box-shadow: 0 0 28px var(--accent-glow);
    margin: 0 auto 1.2rem;
}
.score-ring .score-num  { font-size: 2.2rem; font-weight: 800; color: var(--accent-2) !important; margin: 0; }
.score-ring .score-label{ font-size: .75rem; color: var(--text-secondary) !important; }

.chat-user, .chat-ai {
    border-radius: 16px;
    padding: .8rem 1.2rem;
    margin: .5rem 0;
    max-width: 85%;
    font-size: .95rem;
    line-height: 1.55;
}
.chat-user { background: linear-gradient(135deg,#7c3aed,#a855f7); margin-left: auto; color:#fff !important; }
.chat-ai   { background: var(--bg-card); border: 1px solid var(--border); margin-right: auto; }

.metric-tile {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.2rem;
    text-align: center;
}
.metric-tile .val { font-size: 2rem; font-weight: 800; color: var(--accent-2) !important; }
.metric-tile .lbl { font-size: .8rem; color: var(--text-secondary) !important; margin-top: .2rem; }

.section-title {
    color: var(--accent-2) !important;
    font-weight: 700;
    font-size: 1.25rem;
    margin-bottom: 1rem;
    display: flex; align-items: center; gap: .5rem;
}
.divider { border-top: 1px solid var(--border); margin: 1.5rem 0; }
.stSpinner > div { border-top-color: var(--accent-2) !important; }
.stSlider [data-baseweb="slider"] div[role="slider"] { background: var(--accent-1) !important; }
.stTabs [data-baseweb="tab-list"]  { background: transparent; gap: .5rem; }
.stTabs [data-baseweb="tab"]       { background: var(--bg-card); border-radius: 10px; color: var(--text-secondary) !important; }
.stTabs [aria-selected="true"]     { background: var(--accent-1) !important; color: #fff !important; }
[data-testid="stFileUploadDropzone"] {
    background: #1e1e3f !important;
    border: 2px dashed var(--border) !important;
    border-radius: 14px !important;
}
.streamlit-expanderHeader { color: var(--text-primary) !important; }
details summary             { color: var(--text-primary) !important; }
</style>
""", unsafe_allow_html=True)


# ── Helpers ───────────────────────────────────────────────────────────────────
def section_title(icon, text):
    st.markdown(f'<p class="section-title">{icon} {text}</p>', unsafe_allow_html=True)

def chip(text, kind=""):
    return f'<span class="chip {kind}">{text}</span>'

BASE_URL = "http://localhost:8086"

def api_post(path, **kwargs):
    import requests
    try:
        r = requests.post(f"{BASE_URL}{path}", timeout=60, **kwargs)
        r.raise_for_status()
        return r.json(), None
    except Exception as e:
        return None, str(e)

def api_get(path, **kwargs):
    import requests
    try:
        r = requests.get(f"{BASE_URL}{path}", timeout=60, **kwargs)
        r.raise_for_status()
        return r.json(), None
    except Exception as e:
        return None, str(e)


def generate_session_id() -> str:
    return uuid4().hex


# ── Session-state defaults ────────────────────────────────────────────────────
_DEFAULTS = {
    "session_id":        generate_session_id(),
    "chat_history":      [],
    "interview_started": False,
    "resume_uploaded":   False,
    "mcq_questions":     [],
    "mcq_index":         0,
    "mcq_score":         0,
    "mcq_done":          False,
    "skill_result":      None,
    "opt_result":        None,
}
for k, v in _DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 1rem 0 1.5rem;">
        <div style="font-size:2.4rem;">🤖</div>
        <div style="font-weight:800; font-size:1.15rem; color:#f1f0ff;">AI Interview Suite</div>
        <div style="font-size:.75rem; color:#7c3aed; margin-top:.2rem;">Powered by Groq · LangChain</div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        ["🏠 Home", "🎤 AI Interviewer", "🔍 Skill Gap Analyzer",
         "📄 Resume Optimizer", "📝 MCQ Engine"],
        label_visibility="collapsed",
    )

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#9ca3af; font-size:.78rem;">Session Settings</p>', unsafe_allow_html=True)
    if st.button("Generate new session ID", use_container_width=True):
        st.session_state.session_id = generate_session_id()
        st.session_state.resume_uploaded = False
        st.session_state.interview_started = False
        st.session_state.chat_history = []
        st.session_state.mcq_questions = []
        st.session_state.mcq_index = 0
        st.session_state.mcq_score = 0
        st.session_state.mcq_done = False
        st.session_state.skill_result = None
        st.session_state.opt_result = None
        st.rerun()
    st.markdown(f'<span class="chip">Session ID: {st.session_state.session_id}</span>', unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.caption("Ensure the FastAPI backend is running on **http://localhost:8086**")

sid = st.session_state.session_id


# ══════════════════════════════════════════════════════════════════════════════
# 1. HOME
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Home":
    st.markdown("""
    <div class="hero">
        <h1><span class="gradient-text">AI Interview Suite</span></h1>
        <p>A unified platform for AI-powered interviews, skill analysis, resume optimization, and MCQ generation.</p>
    </div>
    """, unsafe_allow_html=True)

    modules = [
        ("🎤", "AI Interviewer",      "Upload your resume and have a live AI-powered mock interview using LLaMA 3.3."),
        ("🔍", "Skill Gap Analyzer",  "Compare your resume skills against a target role and discover gaps."),
        ("📄", "Resume Optimizer",    "Rewrite your resume to match a job description — powered by LLM."),
        ("📝", "MCQ Engine",          "Auto-generate MCQ or short-answer questions for any role and topic."),
    ]
    html = '<div class="mod-grid">'
    for icon, title, desc in modules:
        html += f'<div class="mod-card"><div class="mod-icon">{icon}</div><div class="mod-title">{title}</div><div class="mod-desc">{desc}</div></div>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="metric-tile"><div class="val">4</div><div class="lbl">AI Modules</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-tile"><div class="val">LLaMA 3.3</div><div class="lbl">Core Model (70B)</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-tile"><div class="val">FastAPI</div><div class="lbl">Backend API</div></div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# 2. AI INTERVIEWER
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🎤 AI Interviewer":
    st.markdown('<h2 style="margin-bottom:.2rem;">🎤 AI Interviewer</h2>', unsafe_allow_html=True)
    st.caption("Upload your PDF resume and start a live AI-powered mock interview.")

    # ── layout: controls | chat ───────────────────────────────────────────────
    col_ctrl, col_chat = st.columns([1, 2], gap="large")

    # ─────────────────── LEFT: controls ──────────────────────────────────────
    with col_ctrl:
        section_title("📎", "Resume")
        uploaded = st.file_uploader("PDF only", type=["pdf"], label_visibility="collapsed")

        if uploaded:
            if st.button("📤 Upload & Process"):
                with st.spinner("Processing…"):
                    data, err = api_post(
                        "/chatbot/upload",
                        params={"session_id": sid},
                        files={"file": (uploaded.name, uploaded.getvalue(), "application/pdf")},
                    )
                if err:
                    st.error(f"Upload failed: {err}")
                elif data and "error" in data:
                    st.error(f"Upload error: {data['error']}")
                else:
                    st.session_state.resume_uploaded = True
                    st.success("✅ Resume ready!")

        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

        if st.session_state.resume_uploaded and not st.session_state.interview_started:
            if st.button("🚀 Start Interview"):
                with st.spinner("Starting interview…"):
                    data, err = api_post("/chatbot/start", params={"session_id": sid})
                if err:
                    st.error(f"Error: {err}")
                elif data and "error" in data:
                    st.error(f"{data['error']} — Please re-upload your resume.")
                    st.session_state.resume_uploaded = False
                else:
                    st.session_state.interview_started = True
                    st.session_state.chat_history = [("ai", data.get("question", ""))]
                    st.rerun()

        if st.session_state.interview_started:
            st.markdown("""
            <div style="background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.3);
                        border-radius:10px; padding:.6rem 1rem; margin-bottom:.6rem;">
                <span class="pulse-dot"></span>
                <span style="color:#10b981; font-size:.85rem; font-weight:600; margin-left:6px;">
                    Interview in progress
                </span>
            </div>
            """, unsafe_allow_html=True)

            if st.button("⏹ End Interview"):
                st.session_state.interview_started = False
                st.session_state.chat_history      = []
                st.rerun()

    # ─────────────────── MIDDLE: chat ────────────────────────────────────────
    with col_chat:
        section_title("💬", "Interview Chat")

        if not st.session_state.chat_history:
            st.markdown("""
            <div style="text-align:center; padding:3rem; color:#4b5563;">
                <div style="font-size:3rem;">🎙️</div>
                <p>Upload your resume and click <strong>Start Interview</strong> to begin.<br>
                   Ask clear, concise answers to get the best feedback.</p>
            </div>""", unsafe_allow_html=True)
        else:
            chat_area = st.container(height=420)
            with chat_area:
                for role, msg in st.session_state.chat_history:
                    cls = "chat-user" if role == "user" else "chat-ai"
                    st.markdown(f'<div class="{cls}">{msg}</div>', unsafe_allow_html=True)

        if st.session_state.interview_started:
            with st.form("answer_form", clear_on_submit=True):
                user_ans  = st.text_area("", placeholder="Type your answer here…",
                                         height=90, label_visibility="collapsed")
                submitted = st.form_submit_button("Send ➤")
                if submitted and user_ans.strip():
                    with st.spinner("AI is responding…"):
                        data, err = api_post(
                            "/chatbot/answer",
                            params={"session_id": sid, "user_input": user_ans.strip()},
                        )
                    if err:
                        st.error(f"Error: {err}")
                    elif data and "error" in data:
                        st.error(f"{data['error']} — Please re-upload your resume and restart the interview.")
                        st.session_state.interview_started = False
                        st.session_state.resume_uploaded   = False
                    else:
                        st.session_state.chat_history.append(("user", user_ans.strip()))
                        st.session_state.chat_history.append(("ai", data.get("question", "")))
                        st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# 3. SKILL GAP ANALYZER
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🔍 Skill Gap Analyzer":
    st.markdown('<h2 style="margin-bottom:.2rem;">🔍 Skill Gap Analyzer</h2>', unsafe_allow_html=True)
    st.caption("Compare your resume skills to a target role and discover what to learn.")

    col_l, col_r = st.columns([1, 2], gap="large")
    with col_l:
        section_title("🎯", "Parameters")
        role = st.text_input("Target Role", placeholder="e.g. Data Scientist, ML Engineer")
        if st.button("🔎 Analyze"):
            if not role.strip():
                st.warning("Please enter a role.")
            else:
                with st.spinner("Analyzing…"):
                    data, err = api_post("/analyzer/analyze", json={"session_id": sid, "role": role})
                if err:
                    st.error(f"Error: {err}")
                elif "error" in data:
                    st.error(data["error"] + " — Upload a resume first via AI Interviewer.")
                else:
                    st.session_state.skill_result = data
                    st.rerun()

    with col_r:
        result = st.session_state.skill_result
        if result is None:
            st.markdown('<div style="text-align:center;padding:3rem;color:#4b5563;"><div style="font-size:3rem;">📊</div><p>Enter a role and click Analyze.</p></div>', unsafe_allow_html=True)
        else:
            score = result.get("score", 0)
            pct   = round(score * 100, 1) if score <= 1 else score
            st.markdown(f'<div class="score-ring"><span class="score-num">{pct}%</span><span class="score-label">Match Score</span></div>', unsafe_allow_html=True)

            tab1, tab2, tab3 = st.tabs(["✅ Matched", "❌ Missing", "📚 Learning Path"])
            with tab1:
                common = result.get("common_skills", [])
                st.markdown(" ".join(chip(s, "ok") for s in common) if common else "No matches.", unsafe_allow_html=True)
            with tab2:
                missing = result.get("missing_skills", [])
                st.markdown(" ".join(chip(s, "miss") for s in missing) if missing else "🎉 No gaps!", unsafe_allow_html=True)
            with tab3:
                recs = result.get("recommendations", [])
                for i, r in enumerate(recs if isinstance(recs, list) else [], 1):
                    st.markdown(f"**{i}.** {r}")


# ══════════════════════════════════════════════════════════════════════════════
# 4. RESUME OPTIMIZER
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📄 Resume Optimizer":
    st.markdown('<h2 style="margin-bottom:.2rem;">📄 Resume Optimizer</h2>', unsafe_allow_html=True)
    st.caption("Tailors your resume to a specific job description using AI rewriting.")

    col_l, col_r = st.columns([1, 2], gap="large")
    with col_l:
        section_title("📋", "Job Description")
        jd = st.text_area("JD", placeholder="Paste the full job description here…",
                           height=260, label_visibility="collapsed")
        if st.button("⚡ Optimize Resume"):
            if not jd.strip():
                st.warning("Paste a job description first.")
            else:
                with st.spinner("Optimizing with AI…"):
                    data, err = api_post("/optimizer/optimize", json={"session_id": sid, "job_description": jd})
                if err:
                    st.error(f"Error: {err}")
                elif "error" in data:
                    st.error(data["error"] + " — Upload a resume first.")
                else:
                    st.session_state.opt_result = data
                    st.rerun()

    with col_r:
        result = st.session_state.opt_result
        if result is None:
            st.markdown('<div style="text-align:center;padding:3rem;color:#4b5563;"><div style="font-size:3rem;">✍️</div><p>Paste a JD and click Optimize Resume.</p></div>', unsafe_allow_html=True)
        else:
            score      = result.get("score", 0)
            pct        = round(score * 100, 1) if score <= 1 else score
            miss_count = len(result.get("missing_skills", []))
            c1, c2     = st.columns(2)
            with c1:
                st.markdown(f'<div class="metric-tile"><div class="val">{pct}%</div><div class="lbl">Skill Match</div></div>', unsafe_allow_html=True)
            with c2:
                st.markdown(f'<div class="metric-tile"><div class="val">{miss_count}</div><div class="lbl">Skills to Add</div></div>', unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            with st.expander("🔑 Missing Skills", expanded=True):
                missing = result.get("missing_skills", [])
                st.markdown(" ".join(chip(s, "miss") for s in missing) if missing else "Great match!", unsafe_allow_html=True)
            with st.expander("📚 Recommendations"):
                recs = result.get("recommendations", [])
                for i, r in enumerate(recs if isinstance(recs, list) else [], 1):
                    st.markdown(f"**{i}.** {r}")

            section_title("📝", "Optimized Resume")
            opt_resume = result.get("optimized_resume", "")
            st.text_area("", value=opt_resume, height=350, label_visibility="collapsed")
            st.download_button("⬇️ Download", data=opt_resume,
                               file_name="optimized_resume.txt", mime="text/plain")


# ══════════════════════════════════════════════════════════════════════════════
# 5. MCQ ENGINE
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📝 MCQ Engine":
    st.markdown('<h2 style="margin-bottom:.2rem;">📝 MCQ Engine</h2>', unsafe_allow_html=True)
    st.caption("Generate and attempt AI-created MCQs or short-answer questions for placement prep.")

    col_l, col_r = st.columns([1, 2], gap="large")
    with col_l:
        section_title("⚙️", "Question Settings")
        role       = st.text_input("Role",  placeholder="e.g. Backend Developer")
        topic      = st.text_input("Topic", placeholder="e.g. System Design")
        q_type     = st.selectbox("Question Type", ["mcq", "text"])
        difficulty = st.select_slider("Difficulty", options=["easy", "medium", "hard"], value="medium")
        n_qs       = st.slider("Number of Questions", 1, 10, 5)

        if st.button("🎲 Generate Questions"):
            if not role.strip() or not topic.strip():
                st.warning("Fill in Role and Topic.")
            else:
                with st.spinner(f"Generating {n_qs} questions…"):
                    data, err = api_post(
                        "/generation/generate_question",
                        params={"role": role, "topic": topic, "n": n_qs,
                                "difficulty": difficulty, "question_type": q_type},
                    )
                if err:
                    st.error(f"Error: {err}")
                else:
                    st.session_state.mcq_questions = data
                    st.session_state.mcq_index     = 0
                    st.session_state.mcq_score     = 0
                    st.session_state.mcq_done      = False
                    st.rerun()

        if st.session_state.mcq_questions:
            if st.button("🔄 Reset Quiz"):
                st.session_state.mcq_questions = []
                st.session_state.mcq_index     = 0
                st.session_state.mcq_score     = 0
                st.session_state.mcq_done      = False
                st.rerun()

    with col_r:
        questions = st.session_state.mcq_questions

        if not questions:
            st.markdown('<div style="text-align:center;padding:3rem;color:#4b5563;"><div style="font-size:3rem;">📋</div><p>Configure settings and click Generate Questions.</p></div>', unsafe_allow_html=True)
        elif st.session_state.mcq_done:
            total   = len(questions)
            correct = st.session_state.mcq_score
            pct     = round(correct / total * 100)
            emoji   = "🎉" if pct >= 70 else ("⚠️" if pct >= 40 else "❌")
            verdict = "Excellent work!" if pct >= 70 else ("Keep practising." if pct >= 40 else "Review the material.")
            st.markdown(f"""
            <div class="score-ring" style="width:150px;height:150px;">
                <span class="score-num">{pct}%</span>
                <span class="score-label">{correct}/{total} correct</span>
            </div>
            <div style="text-align:center;font-size:2rem;">{emoji}</div>
            <div style="text-align:center;color:#c4b5fd;margin-top:.5rem;">{verdict}</div>
            """, unsafe_allow_html=True)
        else:
            idx   = st.session_state.mcq_index
            q     = questions[idx]
            total = len(questions)

            st.markdown(f'<p style="color:#7c3aed;font-size:.85rem;font-weight:600;">Question {idx+1} of {total}</p>', unsafe_allow_html=True)
            st.progress(idx / total)
            st.markdown(f'<div class="ai-card"><strong>{q.get("question","")}</strong></div>', unsafe_allow_html=True)

            is_mcq = "options" in q
            with st.form(f"q_form_{idx}"):
                if is_mcq:
                    opts   = q.get("options", {})
                    choice = st.radio(
                        "Pick an option", options=list(opts.keys()),
                        format_func=lambda k: f"{k}: {opts[k]}",
                        label_visibility="collapsed",
                    )
                    user_answer = choice
                else:
                    user_answer = st.text_area("Your Answer", height=120, label_visibility="collapsed")

                if st.form_submit_button("Submit Answer ➤"):
                    explanation = q.get("explanation", "")
                    if is_mcq:
                        correct_label = q.get("correct_Label", "")
                        if user_answer == correct_label:
                            st.session_state.mcq_score += 1
                            st.success(f"✅ Correct!  Answer: **{correct_label}**")
                        else:
                            st.error(f"❌ Wrong.  Correct: **{correct_label}**")
                        if explanation:
                            st.info(f"💡 {explanation}")
                    else:
                        st.info(f"💡 **Model Answer:** {q.get('answer','')}\n\n{explanation}")

                    time.sleep(1.5)
                    if idx + 1 >= total:
                        st.session_state.mcq_done = True
                    else:
                        st.session_state.mcq_index += 1
                    st.rerun()


