# Past Paper AI Backend

## Overview

Past Paper AI is an AI-powered FastAPI backend that extracts mathematics questions from past papers using OCR and PDF parsing, classifies them into chapters, topics, and difficulty levels, and provides TF-IDF, Semantic, and Hybrid Similarity Search.

## Features

- PDF Upload

- OCR

- Question Segmentation

- Question Classification

- Chapter Detection

- Topic Detection

- Difficulty Prediction

- TF-IDF Search

- Semantic Search

- Hybrid Search

- Statistics API

- FastAPI Backend

- Swagger Documentation

## Tech Stack

- Python

- FastAPI

- Pydantic

- PyMuPDF

- RapidOCR

- Sentence Transformers

- Scikit Learn

- Torch

- Uvicorn

## Project Structure

app/
    api/
    classification/
    ingestion/
    schemas/
    segmentation/
    services/
    similarity/
    utils/

data/

resources/

tests/

## Run

```bash
git clone YOUR_GITHUB_LINK

cd past-paper-ai

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

## API

- GET /

- GET /health

- GET /questions

- GET /question/{id}

- GET /search

- GET /similar/{id}

GET /semantic-similar/{id}

- GET /hybrid-similar/{id}

- GET /stats

- POST /upload

## Architecture

- Client

  ↓

- FastAPI

  ↓

- Services

  ↓

- Classification

  Similarity

- OCR

  ↓

- PDF

## Future Improvements

- Authentication

- Database

- FAISS

- Redis

- LLM

- Question Recommendation

- Student Dashboard

## Author

- Muhammad Farhan
- AI Engineering Intern
- Tarc Solutions