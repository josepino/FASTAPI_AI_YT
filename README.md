# FastAPI AI Gemini Chat

A FastAPI-based chat API leveraging Google's Gemini Generative AI, featuring configurable rate limiting and support for system prompts.

---

## Features

- **AI Chat**: Interact with Google Gemini via a simple API.
- **Rate Limiting**: Per-user and global request limits to prevent abuse.
- **System Prompts**: Easily set global instructions for the AI model.
- **Environment Variable Security**: API key is loaded from a secure file.
- **Modular Structure**: Clean, maintainable, and extensible codebase.

---

## Requirements

- Python 3.8+
- Google Gemini API Key
- [Google Generative AI Python SDK](https://github.com/google/generative-ai-python)
- FastAPI
- Uvicorn
- python-dotenv

---

## Installation

```bash
git clone https://github.com/your_username/FastAPI_AI_YT.git
cd FastAPI_AI_YT
python -m venv env
source env/bin/activate
pip install -r requirements.txt
```

Create a file named `gemini_api_data.env` (or `.env`) in the project root:

```
GEMINI_API_KEY=your_gemini_api_key
```

> **Important:**  
> Do **not** commit your `.env` or `gemini_api_data.env` file. Add them to your `.gitignore`.

---

## Usage

### Start the server

```bash
uvicorn main:app --reload
```

The API will be available at [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

### Endpoints

#### `GET /`
Health check endpoint.

#### `POST /chat`
Send a prompt to the Gemini model.

**Request:**
```json
{
  "prompt": "Write a hello world in PHP"
}
```

**Response:**
```json
{
  "response": "Okay, here is the hello world example in PHP:\n\n<?php\necho \"Hello, world!\";\n?>"
}
```

---

## Customization

- **System Prompt:**  
  Place a `system_prompt.md` file in the project root to set a global instruction for the AI model.

- **Rate Limiting:**  
  Adjust limits in `throttling.py`:
  - `AUTH_RATE_LIMIT`, `AUTH_TIME_WINDOW_SECONDS` for authenticated users.
  - `GLOBAL_RATE_LIMIT`, `GLOBAL_TIME_WINDOW_SECONDS` for unauthenticated/global users.

---

## Security

- **Never commit your API key or environment files.**
- Always use environment variables for sensitive data.

---

## Credits

Based on [this YouTube video](https://www.youtube.com/watch?v=uDUfZyNXFX0&list=PL4S4vV59nTUPG_TLmbiGIqs_arDkcq-KC&index=2).

