# AI CV Analyzer

A FastAPI service that extracts text and known skills from PDF résumés and compares them with a job description.

## Requirements

- Python 3.14

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API documentation.

## Endpoints

- `GET /` returns a health message.
- `POST /cv-oku` accepts a PDF as multipart field `dosya`.
- `POST /eslestir` accepts `dosya` and a job description in `ilan`.

Matching uses a fixed list of skills and text search. Section extraction includes project-specific example rules and may need adapting for other résumés.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```
