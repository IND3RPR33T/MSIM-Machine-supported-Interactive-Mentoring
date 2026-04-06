# MSIM AI Service

This service provides AI logic for MSIM application, including chatbots, quizzes, document summarization, and RAG.

## Project Structure

- `app/`: Source code for the application.
  - `main.py`: Entry point for the FastAPI/Flask app.
  - `api/`: API endpoints.
  - `core/`: Core configurations and prompts.
  - `services/`: Core logic for AI features.
  - `rag/`: RAG pipeline.
  - `utils/`: Helpers.
  - `schemas/`: Request/Response formats.
- `data/`: Documents and notes.
- `tests/`: Project tests.
- `run.py`: Script to run the server.

## Installation

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python run.py
```
