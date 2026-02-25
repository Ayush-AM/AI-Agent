# 📄 AI Resume Analyzer & Coach

An AI-powered resume analysis agent built with LangGraph, Groq (Llama 3.1), and Streamlit.

## Features
- **Resume Scoring** — Get a score out of 10 with detailed breakdown
- **Section Analysis** — Individual feedback on each resume section
- **ATS Compatibility Check** — See how your resume performs with tracking systems
- **Rewrite Suggestions** — AI rewrites weak sections for you
- **Job Tailoring** — Provide a job description to get role-specific advice
- **Chat Memory** — Follow-up questions remember your resume context
- **History Tracking** — All analyses saved to SQLite database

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
