# EduLingo — Real-Time Multilingual Classroom Support

Lightweight demo of a real-time, context-aware translation assistant for multilingual classrooms. Built using Streamlit for the frontend and a simple Python backend that can run in a demo/offline mode or use Hugging Face models when available.

Features
- Real-time text translation (demo rule-based + optional Hugging Face transformers)
- Glossary support for educational terminology
- Feedback logging for translation corrections

This repository is a minimal, runnable prototype intended for classroom demos and further extension.

## Quick start

1. Create a virtual environment and install dependencies (see `requirements.txt`).

2. Run the app:

    streamlit run "app.py"

3. Open the browser at the shown Streamlit URL.

## Notes
- The demo translator is rule-based and intended for offline demos. For production or higher-quality translations, enable the Hugging Face mode and provide an internet connection.
- See `backend/translator.py` for the translation logic and glossary application.

## Setup (Windows)

1. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run Streamlit:

```powershell
streamlit run app.py
```

If you don't want to install heavy ML libraries, you can remove `transformers`, `torch`, and `sentencepiece` from `requirements.txt` — the demo mode works without them.

## Files of interest

- `app.py` — Streamlit frontend
- `backend/translator.py` — translation logic (demo + optional Hugging Face)
- `data/glossary.json` — sample glossary
- `tests/` — unit tests (run with `pytest`)

