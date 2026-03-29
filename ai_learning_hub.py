import streamlit as st
import requests
import json

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Learning Hub",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# THEME TOGGLE (stored in session state, applied via CSS injection)
# ─────────────────────────────────────────────────────────────────────────────
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# ─────────────────────────────────────────────────────────────────────────────
# CSS — light and dark variants
# ─────────────────────────────────────────────────────────────────────────────
LIGHT_CSS = """
    --bg:       #fdf6ec;
    --card:     #ffffff;
    --text:     #2d2013;
    --text2:    #6b5740;
    --border:   #e8d5bc;
    --primary:  #e8622a;
    --primary2: #f4a240;
    --accent:   #4caf88;
    --tag-bg:   #fde8d5;
    --tag-text: #c44a10;
    --shelf:    #c4864a;
    --tip-fun:  #fff8e1;
    --tip-key:  #e8f4fd;
    --tip-adv:  #f3e8fd;
    --input-bg: #fff8f0;
    --header-from: #e8622a;
    --header-to:   #f4a240;
"""

DARK_CSS = """
    --bg:       #1a1208;
    --card:     #2e1f0f;
    --text:     #f5e6d0;
    --text2:    #c4a882;
    --border:   #5a3a1a;
    --primary:  #f47840;
    --primary2: #f4b860;
    --accent:   #5dcca0;
    --tag-bg:   #4a2510;
    --tag-text: #f4a060;
    --shelf:    #8b5a28;
    --tip-fun:  #2a2000;
    --tip-key:  #0a1828;
    --tip-adv:  #180a28;
    --input-bg: #2e1f0f;
    --header-from: #c04820;
    --header-to:   #d48828;
"""

theme_vars = DARK_CSS if st.session_state.dark_mode else LIGHT_CSS

st.markdown(f"""
<style>
:root {{ {theme_vars} }}

/* Force Streamlit backgrounds */
.stApp, [data-testid="stAppViewContainer"] {{
    background: var(--bg) !important;
    color: var(--text) !important;
}}
[data-testid="stSidebar"] {{
    background: var(--card) !important;
    border-right: 2px solid var(--border) !important;
}}
[data-testid="stSidebar"] * {{
    color: var(--text) !important;
}}

/* Typography */
* {{ font-family: 'Segoe UI', system-ui, sans-serif; }}
h1, h2, h3 {{ color: var(--text) !important; }}
p, li, label, div {{ color: var(--text) !important; }}

/* Header band */
.hub-header {{
    background: linear-gradient(135deg, var(--header-from) 0%, var(--header-to) 100%);
    padding: 1.4rem 2rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1rem;
    box-shadow: 0 6px 24px rgba(0,0,0,0.15);
}}
.hub-header h1 {{ color: white !important; margin: 0; font-size: 1.9rem; font-weight: 900; }}
.hub-header p  {{ color: rgba(255,255,255,0.88) !important; margin: 0; font-size: 0.9rem; }}

/* Cards */
.result-card {{
    background: var(--card);
    border: 2px solid var(--border);
    border-radius: 20px;
    padding: 1.75rem 2rem;
    box-shadow: 0 6px 24px rgba(0,0,0,0.08);
    animation: slideUp 0.35s ease;
    margin-bottom: 1.5rem;
}}
@keyframes slideUp {{
    from {{ opacity: 0; transform: translateY(14px); }}
    to   {{ opacity: 1; transform: translateY(0);    }}
}}
.result-title {{
    font-size: 1.7rem;
    font-weight: 900;
    color: var(--primary) !important;
    margin-bottom: 0.2rem;
}}
.result-subtitle {{
    font-size: 0.88rem;
    color: var(--text2) !important;
    font-style: italic;
    margin-bottom: 1rem;
}}
.age-badge {{
    display: inline-block;
    background: var(--primary);
    color: white !important;
    border-radius: 50px;
    padding: 0.25rem 0.85rem;
    font-size: 0.78rem;
    font-weight: 800;
    margin-bottom: 1rem;
}}
.explanation-text {{
    font-size: 1.02rem;
    line-height: 1.85;
    color: var(--text) !important;
    font-weight: 500;
}}

/* Toy-room analogy box */
.analogy-box {{
    background: var(--tag-bg);
    border: 2px dashed var(--border);
    border-radius: 14px;
    padding: 1rem 1.25rem;
    margin-bottom: 1.25rem;
    font-size: 0.92rem;
    color: var(--tag-text) !important;
    font-weight: 700;
    font-style: italic;
}}

/* Tip boxes */
.tip-box {{
    border-radius: 12px;
    padding: 0.9rem 1.1rem;
    margin-top: 0.9rem;
    font-size: 0.9rem;
    line-height: 1.65;
}}
.tip-fun {{ background: var(--tip-fun); border: 2px solid #f4c840; color: #7a6010 !important; }}
.tip-key {{ background: var(--tip-key); border: 2px solid #5b8dee; color: var(--text2) !important; }}
.tip-adv {{ background: var(--tip-adv); border: 2px solid #9b6fd4; color: var(--text2) !important; }}
.tip-box strong {{ color: inherit !important; }}

/* Concept chips */
.chip-grid {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 0.5rem;
}}
.concept-chip {{
    background: var(--tag-bg);
    border: 2px solid var(--border);
    border-radius: 50px;
    padding: 0.35rem 0.85rem;
    font-size: 0.82rem;
    font-weight: 700;
    color: var(--tag-text) !important;
    cursor: pointer;
    transition: all 0.18s;
    display: inline-block;
}}

/* AI Chat box */
.chat-container {{
    background: var(--card);
    border: 2px solid var(--accent);
    border-radius: 20px;
    overflow: hidden;
    margin-top: 1.5rem;
}}
.chat-header {{
    background: var(--accent);
    padding: 0.85rem 1.4rem;
    color: white !important;
    font-weight: 900;
    font-size: 0.95rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}}
.chat-msg-user {{
    background: var(--primary);
    color: white !important;
    border-radius: 16px 4px 16px 16px;
    padding: 0.6rem 1rem;
    margin: 0.4rem 0 0.4rem 2rem;
    font-size: 0.9rem;
    font-weight: 600;
}}
.chat-msg-ai {{
    background: var(--tag-bg);
    color: var(--text) !important;
    border-radius: 4px 16px 16px 16px;
    padding: 0.6rem 1rem;
    margin: 0.4rem 2rem 0.4rem 0;
    font-size: 0.9rem;
    font-weight: 500;
    line-height: 1.6;
    border: 1px solid var(--border);
}}

/* Sidebar inputs */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div {{
    background: var(--input-bg) !important;
    color: var(--text) !important;
    border: 2px solid var(--border) !important;
    border-radius: 10px !important;
}}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {{
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(232,98,42,0.12) !important;
}}

/* Buttons */
.stButton > button {{
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary2) 100%) !important;
    color: white !important;
    font-weight: 800 !important;
    border-radius: 50px !important;
    border: none !important;
    padding: 0.5rem 1.4rem !important;
    transition: all 0.2s !important;
    font-size: 0.9rem !important;
}}
.stButton > button:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 18px rgba(232,98,42,0.35) !important;
}}

/* Divider */
hr {{ border-color: var(--border) !important; }}

/* Scrollbar */
::-webkit-scrollbar {{ width: 6px; }}
::-webkit-scrollbar-track {{ background: var(--bg); }}
::-webkit-scrollbar-thumb {{ background: var(--border); border-radius: 4px; }}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────────────────────
if "age_level" not in st.session_state:
    st.session_state.age_level = "10 years old"
if "concept_input" not in st.session_state:
    st.session_state.concept_input = ""
if "last_result" not in st.session_state:
    st.session_state.last_result = None          # {concept, explanation, analogy}
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []           # list of {role, content}
if "grok_api_key" not in st.session_state:
    st.session_state.grok_api_key = ""
if "grok_model" not in st.session_state:
    st.session_state.grok_model = "llama-3.3-70b-versatile"

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")

    # Theme toggle
    theme_label = "☀️ Switch to Light Mode" if st.session_state.dark_mode else "🌙 Switch to Dark Mode"
    if st.button(theme_label, use_container_width=True):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

    st.markdown("---")

    # Age selector
    st.markdown("### 🎂 Your Age Level")
    age_options = [
        "5 years old 👶",
        "10 years old 🧒",
        "15 years old 👦",
        "20 years old 🧑",
        "25 years old 👨",
    ]
    st.session_state.age_level = st.selectbox(
        "Explain concepts as if I am:",
        age_options,
        index=1,
        label_visibility="collapsed",
    )

    st.markdown("---")

    # Groq API key
    st.markdown("### 🤖 Groq API Key")
    st.caption("Enter your Groq API key. Get one free at [console.groq.com](https://console.groq.com).")
    api_key_input = st.text_input(
        "API Key",
        value=st.session_state.grok_api_key,
        type="password",
        placeholder="gsk_xxxxxxxxxxxxxxxx",
        label_visibility="collapsed",
    )
    if api_key_input != st.session_state.grok_api_key:
        st.session_state.grok_api_key = api_key_input
        st.session_state.chat_history = []

    if st.session_state.grok_api_key:
        st.success("✅ Groq AI connected")
    else:
        st.warning("⚠️ No API key — get one free at console.groq.com")

    # Model selector
    st.markdown("### 🧠 Model")
    model_options = {
        "Llama 3.1 8B  (cheapest ✅ $0.05/1M)": "llama-3.1-8b-instant",
        "Llama 3.3 70B  (more capable)":         "llama-3.3-70b-versatile",
    }
    selected_model_label = st.selectbox(
        "Model",
        list(model_options.keys()),
        index=0,
        label_visibility="collapsed",
    )
    st.session_state.grok_model = model_options[selected_model_label]

    st.markdown("---")

    # Popular concepts
    st.markdown("### 💡 Popular Concepts")
    popular = [
        "Artificial Intelligence", "Machine Learning", "Neural Networks",
        "Deep Learning", "Transformer", "Embeddings", "Tokenisation",
        "RAG", "Vector RAG", "Knowledge Graph", "Ontology", "MCP",
        "Supervised Learning", "Reinforcement Learning", "Backpropagation",
        "Hallucination", "Fine-tuning", "Prompt Engineering",
    ]
    for concept in popular:
        if st.button(concept, key=f"pop_{concept}", use_container_width=True):
            st.session_state.concept_input = concept
            st.session_state.chat_history = []
            st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# GROK API CALL
# ─────────────────────────────────────────────────────────────────────────────
def call_groq(messages: list, api_key: str, model: str = "llama-3.3-70b-versatile") -> str:
    """Call Groq API and return assistant reply text."""
    try:
        resp = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": model,
                "messages": messages,
                "max_tokens": 1024,
            },
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"].strip()
    except requests.exceptions.HTTPError as e:
        status = e.response.status_code if e.response is not None else "?"
        body   = e.response.text        if e.response is not None else ""
        if status == 401:
            return "❌ Invalid API key — please double-check your Groq key in the sidebar."
        if status == 404:
            return "❌ Model not found. Your API key may not have access to this model yet."
        return f"❌ Groq API error ({status}): {body[:300]}"
    except requests.exceptions.Timeout:
        return "❌ Request timed out. Groq took too long — please try again."
    except Exception as e:
        return f"❌ Unexpected error: {str(e)}"


def build_explanation_prompt(concept: str, age_level: str) -> list:
    """Build the messages list for the initial explanation call."""
    age_num = age_level.split()[0]  # e.g. "10"

    system = (
        "You are an enthusiastic AI educator who explains complex AI/tech concepts clearly and memorably. "
        "Your style is warm, encouraging, and uses vivid real-world analogies — especially toy-room or everyday-object metaphors for younger audiences along with visual images as examples like color objects etc "
        "Always structure your response in exactly this JSON format (no markdown fences, just raw JSON):\n"
        "{\n"
        '  "concept": "<cleaned concept name>",\n'
        '  "analogy": "<one-sentence toy-room or everyday analogy that makes it click>",\n'
        '  "explanation": "<age-appropriate explanation, 3-6 sentences>"\n'
        "}\n"
        "Keep the tone appropriate for the age. "
        "For age 5-8: very simple, playful, emoji-friendly. "
        "For age 9-12: clear, relatable, light tech. "
        "For age 13-16: introduces correct terminology, conceptual depth. "
        "For age 17-22: technical accuracy, some maths/code references. "
        "For age 23+: graduate-level depth, research context, trade-offs."
    )

    user = (
        f"Explain the AI/tech concept '{concept}' to someone who is {age_num} years old. "
        f"Use the toy-room analogy style where it fits naturally. "
        f"Return ONLY valid JSON, no extra text."
    )

    return [
        {"role": "system", "content": system},
        {"role": "user",   "content": user},
    ]


def build_chat_system(concept: str, age_level: str, explanation: str) -> str:
    """System prompt for follow-up chat about a concept."""
    age_num = age_level.split()[0]
    return (
        f"You are a friendly AI tutor helping a {age_num}-year-old understand '{concept}'. "
        f"Here is the explanation you already gave them:\n\n{explanation}\n\n"
        "Answer their follow-up questions clearly, at the same age-appropriate level. "
        "Keep answers concise (2-4 sentences). Use analogies when helpful. "
        "If they ask about something unrelated to the concept, gently steer back."
    )


# ─────────────────────────────────────────────────────────────────────────────
# TIP HTML helpers
# ─────────────────────────────────────────────────────────────────────────────
def tip_html(age_level: str) -> str:
    age_num = int(age_level.split()[0])
    if age_num <= 8:
        return '<div class="tip-box tip-fun">🌟 <strong>Fun Fact!</strong> AI is all around you — in your games, your phone\'s camera, and even helping doctors!</div>'
    elif age_num <= 12:
        return '<div class="tip-box tip-key">🎯 <strong>Remember:</strong> AI learns from examples &nbsp;•&nbsp; More data = smarter AI &nbsp;•&nbsp; Different AIs are good at different tasks</div>'
    elif age_num <= 16:
        return '<div class="tip-box tip-key">💡 <strong>Pro tip:</strong> Try to implement a small version of this concept in code — coding it reveals gaps in understanding faster than reading.</div>'
    else:
        return '<div class="tip-box tip-adv">🔬 <strong>Go deeper:</strong> Search ArXiv for recent papers, check Papers With Code for benchmarks, and try an open-source implementation.</div>'


# ─────────────────────────────────────────────────────────────────────────────
# MAIN HEADER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hub-header">
    <span style="font-size:2.4rem">🤖</span>
    <div>
        <h1>AI Learning Hub</h1>
        <p>Powered by Groq · Llama 3.1 · Explains <em>any</em> AI concept at your level</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SEARCH ROW
# ─────────────────────────────────────────────────────────────────────────────
col_input, col_btn = st.columns([4, 1])
with col_input:
    concept_typed = st.text_input(
        "Concept",
        value=st.session_state.concept_input,
        placeholder="Type any AI concept… e.g. Attention Mechanism, RAG, Embeddings, Hallucination",
        label_visibility="collapsed",
        key="main_input",
    )
with col_btn:
    explain_clicked = st.button("🔍 Explain", use_container_width=True)

# Sync text input back to session state
if concept_typed != st.session_state.concept_input:
    st.session_state.concept_input = concept_typed
    st.session_state.last_result = None
    st.session_state.chat_history = []

# ─────────────────────────────────────────────────────────────────────────────
# EXPLAIN FLOW
# ─────────────────────────────────────────────────────────────────────────────
concept_query = st.session_state.concept_input.strip()

if explain_clicked and concept_query:
    if not st.session_state.grok_api_key:
        st.error("⚠️ Please enter your Groq API key in the sidebar to generate AI explanations.")
    else:
        with st.spinner(f"🧠 Llama is thinking about **{concept_query}**…"):
            messages = build_explanation_prompt(concept_query, st.session_state.age_level)
            raw = call_groq(messages, st.session_state.grok_api_key, st.session_state.grok_model)

        # Parse JSON response
        try:
            # Strip any accidental markdown fences
            clean = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
            data = json.loads(clean)
            st.session_state.last_result = data
            st.session_state.chat_history = []   # reset chat on new concept
        except json.JSONDecodeError:
            # Model didn't return clean JSON — show raw as explanation
            st.session_state.last_result = {
                "concept": concept_query,
                "analogy": "",
                "explanation": raw,
            }
            st.session_state.chat_history = []

# ─────────────────────────────────────────────────────────────────────────────
# SHOW RESULT
# ─────────────────────────────────────────────────────────────────────────────
if st.session_state.last_result:
    result = st.session_state.last_result
    concept_name = result.get("concept", concept_query).title()
    analogy      = result.get("analogy", "")
    explanation  = result.get("explanation", "")

    # Main result card
    st.markdown(f"""
    <div class="result-card">
        <div class="result-title">📖 {concept_name}</div>
        <div class="result-subtitle">Explained for: {st.session_state.age_level}</div>
        <div class="age-badge">🎓 {st.session_state.age_level}</div>
        {"<div class='analogy-box'>🧸 <strong>Think of it this way:</strong> " + analogy + "</div>" if analogy else ""}
        <div class="explanation-text">{explanation}</div>
        {tip_html(st.session_state.age_level)}
    </div>
    """, unsafe_allow_html=True)

    # ── FOLLOW-UP CHAT ─────────────────────────────────────────────────────
    st.markdown("""
    <div class="chat-container">
        <div class="chat-header">💬 Ask a follow-up question about this concept</div>
    </div>
    """, unsafe_allow_html=True)

    # Render existing chat messages
    if st.session_state.chat_history:
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.markdown(f'<div class="chat-msg-user">🙋 {msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-msg-ai">🤖 {msg["content"]}</div>', unsafe_allow_html=True)

    # Chat input
    chat_col, send_col = st.columns([5, 1])
    with chat_col:
        follow_up = st.text_input(
            "Follow-up",
            placeholder=f"e.g. 'Can you give me another example?' or 'How is this used in real life?'",
            label_visibility="collapsed",
            key="follow_up_input",
        )
    with send_col:
        send_clicked = st.button("Send ➤", use_container_width=True, key="send_btn")

    if send_clicked and follow_up.strip():
        if not st.session_state.grok_api_key:
            st.error("⚠️ Groq API key required for chat.")
        else:
            # Build full message chain
            system_msg = build_chat_system(
                concept_name, st.session_state.age_level, explanation
            )
            messages_for_api = [{"role": "system", "content": system_msg}]
            for h in st.session_state.chat_history:
                messages_for_api.append(h)
            messages_for_api.append({"role": "user", "content": follow_up.strip()})

            with st.spinner("🤖 Llama is answering…"):
                ai_reply = call_groq(messages_for_api, st.session_state.grok_api_key, st.session_state.grok_model)

            # Save to history
            st.session_state.chat_history.append({"role": "user",      "content": follow_up.strip()})
            st.session_state.chat_history.append({"role": "assistant",  "content": ai_reply})
            st.rerun()

    # ── EXPLORE RELATED ────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("#### 🔗 Explore Related Concepts")
    related_concepts = [
        "Embeddings", "Tokenisation", "Knowledge Graph", "Ontology",
        "Vector RAG", "MCP", "Transformer", "Backpropagation",
        "Fine-tuning", "Prompt Engineering", "Hallucination", "Attention Mechanism",
    ]
    # Show as clickable chips using columns
    cols = st.columns(6)
    for i, rc in enumerate(related_concepts):
        with cols[i % 6]:
            if st.button(rc, key=f"rel_{rc}"):
                st.session_state.concept_input = rc
                st.session_state.last_result = None
                st.session_state.chat_history = []
                st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# WELCOME STATE (no concept yet)
# ─────────────────────────────────────────────────────────────────────────────
elif not concept_query:
    st.markdown(f"""
    <div class="result-card" style="text-align:center; padding: 2.5rem;">
        <div style="font-size:3rem; margin-bottom:0.75rem">🧸</div>
        <div class="result-title" style="text-align:center">Welcome to the AI Toy Room!</div>
        <div style="color:var(--text2); font-size:1rem; margin-top:0.5rem; font-weight:600;">
            Type <em>any</em> AI concept above — Llama will explain it at exactly your age level.<br>
            Not sure what to explore? Pick from the sidebar or try one below.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 🌟 Good Starting Points")
    starter = [
        ("🤖", "Artificial Intelligence"),
        ("🧠", "Large Language Model"),
        ("🔗", "Neural Networks"),
        ("✂️", "Tokenisation"),
        ("🗺️", "Embeddings"),
        ("📚", "RAG"),
        ("🧤", "MCP"),
        ("🕸️", "Knowledge Graph"),
        ("🎮", "Reinforcement Learning"),
        ("🔄", "Transformer"),
        ("💡", "Prompt Engineering"),
        ("⚠️", "Hallucination"),
    ]
    cols = st.columns(4)
    for i, (emoji, name) in enumerate(starter):
        with cols[i % 4]:
            if st.button(f"{emoji} {name}", key=f"start_{name}", use_container_width=True):
                st.session_state.concept_input = name
                st.session_state.last_result = None
                st.session_state.chat_history = []
                st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align:center; color:var(--text2); font-size:0.82rem; padding:0.5rem;'>"
    "🤖 AI Learning Hub · Powered by <strong>Groq · Llama 3.1 8B</strong> · "
    "Made with ❤️ by Harsh Kaushik"
    "</div>",
    unsafe_allow_html=True,
)
