# FastAPI CRUD API

A simple REST API built with **FastAPI**, **SQLAlchemy**, and **SQLite** that demonstrates complete CRUD operations for managing todos.

## Features

* Create a todo
* Get all todos
* Get a single todo
* Update a todo
* Delete a todo
* Pydantic request/response validation
* SQLite database with SQLAlchemy ORM
* Interactive API documentation with Swagger UI

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Uvicorn
* Pydantic

## Project Structure

```text
fastapi_crud/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── pyproject.toml
├── uv.lock
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/fastapi_crud.git
cd fastapi_crud
```

Install dependencies:

```bash
uv sync
```

## Run the API

```bash
uv run uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically provides interactive documentation.

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## CRUD Endpoints

| Method | Endpoint           | Description         |
| ------ | ------------------ | ------------------- |
| POST   | `/todos`           | Create a todo       |
| GET    | `/todos`           | Get all todos       |
| GET    | `/todos/{todo_id}` | Get a specific todo |
| PUT    | `/todos/{todo_id}` | Update a todo       |
| DELETE | `/todos/{todo_id}` | Delete a todo       |

## Example Request

### Create Todo

```json
{
  "title": "Learn FastAPI",
  "description": "Build a CRUD API"
}
```

### Response

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Build a CRUD API",
  "completed": false
}
```

## Purpose

This project is intended as a practical example of building a CRUD API with FastAPI and connecting it to a relational database using SQLAlchemy.
