# 📜 Pythonist — AI Python Tutor

A conversational AI tutor that teaches Python in a warm, scholarly style.
Built with Groq's LLaMA model and deployed live on Streamlit Cloud.

---

## 🌐 Live Demo
[https://ai-python-tutor-j7ajaylhfyhzvcappbsbvhd.streamlit.app](https://ai-python-tutor-j7ajaylhfyhzvcappbsbvhd.streamlit.app)

---

## 💡 What It Does

- Answers Python questions in a clear, friendly, scholarly tone
- Remembers the full conversation — no repetition needed
- Ends every response with a follow-up question to test your understanding
- Suggests starter topics via clickable chips
- Fully deployed and accessible from any device

---

## 🛠 Tech Stack

- Python
- [Groq API](https://console.groq.com) — blazing fast LLaMA inference
- LLaMA 3.1 8B Instant model
- Streamlit — UI framework and cloud deployment
- python-dotenv — secure API key management

---

## 🎨 Design

Custom parchment-themed UI built with Streamlit and injected CSS.
Inspired by aged paper aesthetics — warm cream tones, serif typography,
ornamental dividers, and smooth fade-in animations.

Fonts: Playfair Display + EB Garamond

---

## 🚀 Run Locally

1. Clone the repo
   ```bash
   git clone https://github.com/SehajModi/ai-python-tutor.git
   cd ai-python-tutor
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Create your `.env` file
   ```bash
   cp .env.example .env
   ```
   Then open `.env` and add your Groq API key.
   Get a free key at https://console.groq.com

4. Run the app
   ```bash
   python -m streamlit run app.py
   ```

---

## 📸 Preview

> Parchment background with lined paper texture, moss green accents,
> serif fonts, and a clean chat interface with animated typing indicators.

---

## 📚 What I Learned

- How to use the Groq API with LLaMA models
- Managing conversation history for multi-turn AI chat
- Injecting custom CSS into Streamlit for full UI control
- Securing API keys with `.env` locally and Streamlit Secrets in production
- Deploying a live AI app on Streamlit Cloud

---

## 🔗 Part of My AI Learning Journey

This is Phase 2 of my hands-on AI internship preparation series.

| Phase | Project | Status |
|-------|---------|--------|
| 1 | Dad Joke + Weather Bot | ✅ Complete |
| 2 | AI Python Tutor | ✅ Live |
| 3 | Research Agent | 🔄 In Progress |
| 4 | PDF Chatbot | ⏳ Coming Soon |
| 5 | Full-Stack AI Assistant | ⏳ Coming Soon |