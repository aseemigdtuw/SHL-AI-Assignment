# SHL Assessment Recommendation Assistant

## Overview

This project is an AI-powered conversational assistant that recommends relevant SHL assessments based on a user's hiring requirements. It uses semantic search to retrieve the most relevant assessments from the SHL product catalog and Gemini to generate natural language recommendations.

## Features

- Conversational recommendation assistant
- Semantic search using Sentence Transformers
- FastAPI backend
- Gemini 2.5 Flash for response generation
- Returns assessment name, URL, duration, remote support, adaptive support, and test type

## Tech Stack

- Python
- FastAPI
- Sentence Transformers
- scikit-learn
- Google Gemini API
- Uvicorn

## Project Structure

```
SHL-AI-Assignment/
│── app.py
│── llm.py
│── retriever.py
│── catalog.json
│── requirements.txt
│── README.md
│── .env (not included)
```

## Installation

```bash
git clone <repository-url>
cd SHL-AI-Assignment
python -m venv venv
```

Activate the virtual environment.

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
GEMINI_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
uvicorn app:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

## API

### GET /health

Returns:

```json
{
  "status": "ok"
}
```

### POST /chat

Example request:

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Looking for Java developer assessments."
    }
  ]
}
```

Example response:

```json
{
  "reply": "...",
  "recommendations": [...],
  "end_of_conversation": false
}
