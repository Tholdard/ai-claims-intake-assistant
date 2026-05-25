# AI Claims Intake Assistant

A FastAPI-based backend prototype that analyzes semi-structured insurance claim text and returns structured outputs such as summary, claim type, urgency, and missing required information.

## Features
- Analyze pasted claim text
- Return structured JSON output
- Validate request input
- Save analysis results to SQLite
- View saved claims with a GET endpoint
- Auto-generated Swagger API docs

## Tech Stack
- Python
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite

## Run the Project

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload