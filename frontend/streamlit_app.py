import html
import os
import uuid

import requests
import streamlit as st

API_URL = os.getenv("GUARDAI_API_URL", "http://127.0.0.1:8000")

SUGGESTIONS = [
    "How do I reset my password?",
    "Where is my order?",
    "Why was I charged twice?",
    "How do I update my billing details?",
]

st.set_page_config(page_title="General Help Center", page_icon="💬", layout="centered")

# ---------------------------------------------------------------- styling
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Figtree:wght@400;500;600&display=swap');

:root {
  color-scheme: dark;
  --ink: #e6edef;
  --ink-soft: #93a4ab;
  --paper: #0e1518;
  --surface: #162126;
  --line: #26343a;
  --accent: #2fb59b;
  --accent-tint: #12302c;
  --on-accent: #06201b;
  --warn: #f0b429;
  --warn-tint: #2e2410;
  --danger: #ff8a80;
  --danger-tint: #331a19;
}

html, body, [data-testid="stApp"], [data-testid="stAppViewContainer"] {
  background: var(--paper);
  color: var(--ink);
  font-family: 'Figtree', system-ui, sans-serif;
}

/* hide default Streamlit chrome */
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none; }
[data-testid="stHeader"] { background: transparent; }

.block-container { max-width: 760px; padding-top: 2.5rem; padding-bottom: 7rem; }

/* header */
.brand { display: flex; align-items: center; gap: .75rem; }
.brand-mark {
  width: 2.5rem; height: 2.5rem; border-radius: .7rem; background: var(--accent);
  display: grid; place-items: center; font-size: 1.25rem; flex: none; color: var(--on-accent);
}
.brand h1 {
  font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700; font-size: 1.6rem;
  letter-spacing: -.01em; margin: 0; padding: 0; line-height: 1.1; color: var(--ink);
}
.brand p { margin: .15rem 0 0; color: var(--ink-soft); font-size: .92rem; }
.rule { border: 0; border-top: 1px solid var(--line); margin: 1.25rem 0 1.5rem; }

/* empty state */
.empty-title {
  font-family: 'Bricolage Grotesque', sans-serif; font-weight: 600;
  font-size: 1.35rem; margin: 1.5rem 0 .25rem; color: var(--ink);
}
.empty-sub { color: var(--ink-soft); margin: 0 0 1.25rem; }

/* buttons */
.stButton > button {
  font-family: 'Figtree', sans-serif; font-weight: 500; text-align: left;
  border: 1px solid var(--line); background: var(--surface); color: var(--ink);
  border-radius: .75rem; padding: .7rem 1rem; transition: border-color .15s, background .15s;
}
.stButton > button:hover { border-color: var(--accent); background: var(--accent-tint); color: var(--ink); }
.stButton > button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.stButton > button:disabled { opacity: .45; }

/* chat messages */
[data-testid="stChatMessage"] { background: transparent; padding: .6rem 0; gap: .85rem; }
[data-testid="stChatMessage"] p { line-height: 1.6; }
[data-testid="stChatMessageAvatarUser"] { background: #2a3a41; color: var(--ink); }
[data-testid="stChatMessageAvatarAssistant"] { background: var(--accent); color: var(--on-accent); }

/* user messages get a bubble, assistant replies stay flat on the page */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {
  background: var(--surface); border: 1px solid var(--line);
  border-radius: 1rem; padding: .65rem 1rem; width: fit-content; max-width: 90%;
}

/* sources */
.sources { display: flex; flex-wrap: wrap; align-items: center; gap: .45rem; margin-top: .6rem; }
.sources-label { color: var(--ink-soft); font-size: .85rem; margin-right: .15rem; }
.chip {
  display: inline-block; padding: .25rem .7rem; border-radius: 999px; font-size: .85rem;
  border: 1px solid var(--line); background: var(--surface); color: var(--accent) !important;
  text-decoration: none !important; transition: border-color .15s, background .15s;
}
.chip:hover { border-color: var(--accent); background: var(--accent-tint); }
.chip:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }

/* status notices */
.notice { margin-top: .75rem; padding: .7rem .95rem; border-radius: .75rem; border-left: 4px solid; font-size: .92rem; }
.notice b { display: block; margin-bottom: .1rem; }
.notice.handoff { background: var(--accent-tint); border-color: var(--accent); }
.notice.blocked { background: var(--warn-tint); border-color: var(--warn); }
.notice.error   { background: var(--danger-tint); border-color: var(--danger); }

/* composer */
[data-testid="stChatInput"] { border-radius: 1rem; border: 1px solid var(--line); background: var(--surface); }
[data-testid="stChatInput"]:focus-within { border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-tint); }
[data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] { background: var(--paper); }

@media (max-width: 640px) {
  .block-container { padding-top: 1.25rem; }
  .brand h1 { font-size: 1.35rem; }
}
</style>
""",
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------- state
def reset_conversation():
    st.session_state.messages = []
    st.session_state.conversation_id = str(uuid.uuid4())


def queue_prompt(text: str):
    st.session_state.pending_prompt = text


if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ---------------------------------------------------------------- rendering
def render_sources(sources):
    if not sources:
        return
    chips = "".join(
        f'<a class="chip" href="{html.escape(s["url"], quote=True)}" '
        f'target="_blank" rel="noopener">{html.escape(s["title"])}</a>'
        for s in sources
    )
    st.markdown(
        f'<div class="sources"><span class="sources-label">Sources</span>{chips}</div>',
        unsafe_allow_html=True,
    )


def render_notice(message):
    status = message.get("status")
    handoff_id = message.get("handoff_id")
    if handoff_id or status == "needs_human":
        ref = f" Reference: {html.escape(str(handoff_id))}." if handoff_id else ""
        text = f'<div class="notice handoff"><b>Handed off to human support</b>This conversation has been prepared for a support agent.{ref}</div>'
    elif status == "blocked":
        text = '<div class="notice blocked"><b>Request not processed</b>This request could not be processed. Try rephrasing your question.</div>'
    elif status == "error":
        text = '<div class="notice error"><b>Support is unavailable</b>The service did not respond. Try again in a few minutes.</div>'
    else:
        return
    st.markdown(text, unsafe_allow_html=True)


def render_message(message):
    avatar = ":material/person:" if message["role"] == "user" else ":material/support_agent:"
    with st.chat_message(message["role"], avatar=avatar):
        if message["role"] == "assistant" and message.get("status") == "error":
            render_notice(message)
            return
        st.markdown(message["content"])
        if message["role"] == "assistant":
            render_sources(message.get("sources"))
            render_notice(message)


def ask_backend(prompt: str) -> dict:
    try:
        response = requests.post(
            f"{API_URL}/api/chat",
            json={
                "question": prompt,
                "conversation_id": st.session_state.conversation_id,
            },
            timeout=90,
        )
        response.raise_for_status()
        result = response.json()
        return {
            "role": "assistant",
            "content": result["answer"],
            "sources": result.get("sources", []),
            "handoff_id": result.get("handoff_id"),
            "status": result.get("status"),
        }
    except (requests.RequestException, KeyError, ValueError):
        return {
            "role": "assistant",
            "content": "The support service is temporarily unavailable. Please try again later.",
            "status": "error",
        }


# ---------------------------------------------------------------- header
head_left, head_right = st.columns([4, 1], vertical_alignment="center")
with head_left:
    st.markdown(
        '<div class="brand"><div class="brand-mark">💬</div><div>'
        "<h1>General Support System</h1>"
        "<p>Support for social media, developer tools, e-commerce and payments, "
        "collaboration, productivity, cloud storage and design, and media and consumer apps.</p>"
        "</div></div>",
        unsafe_allow_html=True,
    )
with head_right:
    st.button(
        "New chat",
        icon=":material/add:",
        on_click=reset_conversation,
        disabled=not st.session_state.messages,
        use_container_width=True,
    )
st.markdown('<hr class="rule">', unsafe_allow_html=True)

# ---------------------------------------------------------------- history / empty state
if not st.session_state.messages and not st.session_state.pending_prompt:
    st.markdown(
        '<div class="empty-title">How can we help?</div>'
        '<p class="empty-sub">Ask a question, or start with one of these.</p>',
        unsafe_allow_html=True,
    )
    cols = st.columns(2)
    for i, suggestion in enumerate(SUGGESTIONS):
        cols[i % 2].button(
            suggestion,
            key=f"suggestion_{i}",
            on_click=queue_prompt,
            args=(suggestion,),
            use_container_width=True,
        )

for message in st.session_state.messages:
    render_message(message)

# ---------------------------------------------------------------- input
typed = st.chat_input("Type your question")
prompt = typed or st.session_state.pending_prompt
st.session_state.pending_prompt = None

if prompt:
    user_message = {"role": "user", "content": prompt}
    st.session_state.messages.append(user_message)
    render_message(user_message)

    with st.chat_message("assistant", avatar=":material/support_agent:"):
        with st.spinner("Searching the help center…"):
            reply = ask_backend(prompt)
    st.session_state.messages.append(reply)
    st.rerun()