# Schema Mock API

![badge0](https://img.shields.io/badge/Python-3.11-3776ab?logo=python&logoColor=white)
![badge1](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi&logoColor=white)

## Overview
A robust service for defining JSON schemas and generating mock data structures for rapid frontend development.

## Features
- CRUD operations for schema definitions.
- In-memory persistence with pre-seeded examples.
- Fully typed with Pydantic for input validation.

## Tech Stack
- Python 3.11
- FastAPI
- Pydantic

## Getting Started
1. `pip install -r requirements.txt`
2. `uvicorn app.main:app --reload`

## API Reference
| Method | Path | Description |
| :--- | :--- | :--- |
| GET | /api/schemas | List all schemas |
| POST | /api/schemas | Create a new schema |
| GET | /api/schemas/{id} | Get schema by ID |
| PUT | /api/schemas/{id} | Update schema |
| DELETE | /api/schemas/{id} | Remove schema |

## Project Structure
```
app/
  routers/    # API endpoint definitions
  schemas/    # Data models
  services/   # Business logic
  main.py     # Entry point
  store.py    # In-memory database
```

## Available Scripts
- `uvicorn app.main:app --reload` (Start development server)

## License
MIT

## Author
Built by [@Edx0n](https://github.com/Edx0n)