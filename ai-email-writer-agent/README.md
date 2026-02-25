# 📧 AI Email Writer Agent

An AI-powered email writing assistant built with LangGraph, Groq (Llama 3.1), and Streamlit.

## Features
- **Smart Email Drafting** — Generates professional emails from context
- **Multiple Tones** — Formal, casual, persuasive, friendly, apologetic
- **Subject Line Suggestions** — Multiple compelling options
- **Tone Adjustment** — Modify tone with follow-up requests
- **Chat Memory** — Remembers context for refining drafts
- **History Tracking** — All drafts saved to SQLite database

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Add your Groq API key to `.env`:
```
GROQ_API_KEY=your_key_here
```

3. Run the app:
```bash
streamlit run frontend.py
```

## Tech Stack
- **LangGraph** — Agent orchestration with memory
- **Groq (Llama 3.1 8B)** — Fast AI inference
- **Streamlit** — Interactive web UI
- **SQLite** — Chat history persistence
