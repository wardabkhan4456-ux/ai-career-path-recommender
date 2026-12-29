# AI Career Path Recommender

Recommends tech job roles to interns, builds a learning path and tracks progress.

## Setup

Use Python 3.11 or 3.12.

```bash
cd career-recommender
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then add your key from https://aistudio.google.com/apikey

## Run

```bash
python app.py
```

Open http://127.0.0.1:5000/api/health
