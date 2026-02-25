# 🔬 AI Research Paper Summarizer Agent

An AI-powered research paper analysis tool built with LangGraph, Groq (Llama 3.1), and Streamlit.

## Features
- **Paper Summary** — Concise 200-300 word summaries
- **Key Findings** — Extract 5-7 key contributions
- **Methodology Breakdown** — Research design, data collection, analysis
- **Critical Analysis** — Strengths, limitations, future directions
- **Q&A Generation** — 5 important Q&A pairs for comprehension
- **Study Notes** — Organized bullet-point notes with key terms
- **Chat Memory** — Follow-up questions for deeper understanding
- **History Tracking** — All summaries saved to SQLite database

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
- **SQLite** — Summary history persistence
