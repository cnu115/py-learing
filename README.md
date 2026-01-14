# AI CRUD API

This is a FastAPI-based web service for managing items with AI-powered sentiment analysis.

## Why FastAPI?

FastAPI is used for this project because it offers several advantages:

- **High Performance**: One of the fastest Python web frameworks, comparable to Node.js and Go.
- **Fast Development**: Allows for rapid API development with automatic request validation and serialization.
- **Type Safety**: Uses Python type hints for automatic data validation and better IDE support.
- **Automatic Documentation**: Generates interactive API documentation with Swagger UI and ReDoc.
- **Modern Standards**: Based on OpenAPI and JSON Schema standards.
- **Asynchronous Support**: Built-in support for async operations, making it suitable for high-concurrency applications.
- **Easy to Learn**: Simple and intuitive syntax, reducing the learning curve.

## Prerequisites

- Python 3.11.1 (exact version required for compatibility)

## Installation

### 1. Install Python 3.11.1

Download and install Python 3.11.1 from the official website: [python.org](https://www.python.org/downloads/release/python-3111/)

- During installation, make sure to check "Add Python to PATH"
- Verify installation by opening a terminal and running: `python --version` (should show 3.11.1)

### 2. Install Dependencies

Navigate to the project directory and install the required packages:

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI (web framework)
- Uvicorn (ASGI server)
- PyMongo (MongoDB driver)
- Pydantic (data validation)
- python-dotenv (environment variables)
- transformers (AI models)
- torch (machine learning)
- requests (HTTP library)

## Running the API

### Option 1: Using Python directly
```bash
python main.py
```

### Option 2: Using Uvicorn (recommended for development)
```bash
uvicorn main:app --reload
```

The server will start on `http://localhost:8000`

## API Endpoints

- `POST /items` - Create a new item with sentiment analysis
- `GET /items/{item_id}` - Get a specific item
- `GET /items` - Get all items
- `PUT /items/{item_id}` - Update an item
- `DELETE /items/{item_id}` - Delete an item
- `GET /health` - Health check

## Usage

You can test the API using tools like:
- Web browser for GET requests
- Postman or curl for all request types
- FastAPI's automatic documentation at `http://localhost:8000/docs`

## Database

The application uses MongoDB. Make sure MongoDB is running locally or update the connection string in `config.py`.