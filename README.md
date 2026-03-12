# AI-Assisted TDD Task API

## Overview
A small FastAPI application built using test-driven development.  
Supports creating, listing, completing, and deleting tasks.

## Running the app
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

## Running tests
pytest

## Design decisions
- In-memory TaskService to keep scope small.
- Shared TaskService instance injected into routes.
- Unit tests for domain logic, API tests for integration.
- Test isolation via setup_function.

## Tradeoffs
- No database.
- Minimal validation.
- No authentication.

## Future improvements
- Add persistence.
- Add Pydantic models.
- Add CI pipeline.