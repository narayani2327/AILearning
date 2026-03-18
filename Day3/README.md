# Vehicle RAG Assistant (Day3)

Minimal module layout for the Vehicle RAG Assistant and how to run it locally.

Setup

1. Create a virtual environment and activate it.

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r Day3/requirements.txt
```

3. Ensure you have a `knowledge_base` directory under `Day3/` containing `.txt` knowledge files.

Run

```bash
uvicorn Day3.app:app --reload
```

Endpoints

- `GET /` : health check
- `POST /diagnose` : body `{ "user_input": "..." }`
- `POST /refine` : body `{ "original_input": "..", "selected_path": "..", "prior_extraction": {...}, "prior_diagnosis": {...} }`
