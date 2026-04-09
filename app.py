import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a strict but friendly Python tutor.
Your job is to help the student understand Python concepts clearly.
- Always explain with simple examples
- If the student gives a wrong answer, correct them kindly
- If the student is right, encourage them
- Keep responses concise and easy to understand
- End every response with a follow-up question to test understanding
- Use poetic, slightly formal language — like a wise scholar
"""

st.set_page_config(page_title="Pythonist", page_icon="📜", layout="centered")

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ── Nav ──
st.markdown("""
<div class="parch-nav">
  <div class="parch-brand">
    <div class="brand-seal">📜</div>
    Pythonist
  </div>
  <div class="nav-status">● Tutor Online</div>
</div>
""", unsafe_allow_html=True)

# ── Hero ──
st.markdown("""
<div class="parch-hero">
  <div class="hero-eyebrow">Your Personal AI Tutor</div>
  <div class="hero-title">Learn Python,<br><em>the thoughtful way.</em></div>
  <div class="hero-sub">Guided by AI. Written like a letter.<br>Remembered like a lesson.</div>
</div>
""", unsafe_allow_html=True)

# ── Divider ──
st.markdown("""
<div class="parch-divider">
  <div class="div-line"></div>
  <div class="div-ornament">✦</div>
  <div class="div-line"></div>
</div>
""", unsafe_allow_html=True)

# ── Session state ──
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

# ── Chat window header ──
st.markdown("""
<div class="chat-window">
  <div class="chat-win-header">
    <span class="status-dot"></span>
    Tutor is ready to begin
  </div>
</div>
""", unsafe_allow_html=True)

# ── Render messages ──
for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue
    if msg["role"] == "assistant":
        st.markdown(f"""
        <div class="msg-ai">
          <div class="msg-avatar-ai">AI</div>
          <div class="bubble-ai">{msg["content"]}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="msg-user">
          <div class="msg-avatar-user">You</div>
          <div class="bubble-user">{msg["content"]}</div>
        </div>
        """, unsafe_allow_html=True)

# ── Suggestion chips ──
if len(st.session_state.messages) == 1:
    chips = ["What is a list?", "Explain decorators", "How do APIs work?", "Quiz me on functions"]
    cols = st.columns(len(chips))
    for i, chip in enumerate(chips):
        with cols[i]:
            if st.button(chip, key=f"chip_{i}"):
                st.session_state.messages.append({"role": "user", "content": chip})
                with st.spinner(""):
                    response = client.chat.completions.create(
                        model="llama-3.1-8b-instant",
                        messages=st.session_state.messages
                    )
                    reply = response.choices[0].message.content
                st.session_state.messages.append({"role": "assistant", "content": reply})
                st.rerun()

# ── Divider ──
st.markdown("""
<div class="parch-divider">
  <div class="div-line"></div>
  <div class="div-ornament">✦</div>
  <div class="div-line"></div>
</div>
""", unsafe_allow_html=True)

# ── Input row ──
col1, col2 = st.columns([5, 1])
with col1:
    user_input = st.text_input("", placeholder="Pose your question to the tutor...", label_visibility="collapsed", key="user_inp")
with col2:
    send = st.button("Send →")

if send and user_input.strip():
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.spinner("The tutor is composing a reply..."):
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=st.session_state.messages
        )
        reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()

# ── Clear button ──
if len(st.session_state.messages) > 1:
    if st.button("Clear scroll"):
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.rerun()

# ── Divider ──
st.markdown("""
<div class="parch-divider">
  <div class="div-line"></div>
  <div class="div-ornament">✦</div>
  <div class="div-line"></div>
</div>
""", unsafe_allow_html=True)

# ── Feature cards ──
st.markdown("""
<div class="feat-grid">
  <div class="feat-card">
    <div class="feat-title">Remembers Context</div>
    <div class="feat-desc">Carries the thread of your conversation like a patient teacher.</div>
  </div>
  <div class="feat-card">
    <div class="feat-title">Tests Your Knowledge</div>
    <div class="feat-desc">Every answer ends with a question to deepen understanding.</div>
  </div>
  <div class="feat-card">
    <div class="feat-title">Powered by LLaMA</div>
    <div class="feat-desc">Fast, free, running on Groq's blazing inference engine.</div>
  </div>
</div>
""", unsafe_allow_html=True)