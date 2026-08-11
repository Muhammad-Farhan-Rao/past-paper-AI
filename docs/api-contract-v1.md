# API Contract v1

## Upload Paper

POST

```
/papers/upload
```

Response

```json
{
  "paperId": "paper_001",
  "status": "UPLOADED"
}
```

---

## Start Processing

POST

```
/processing/start
```

Request

```json
{
  "paperId": "paper_001"
}
```

Response

```json
{
  "runId": "run_001",
  "status": "PROCESSING"
}
```

---

## Processing Status

GET

```
/processing/{runId}
```

Response

```json
{
  "runId": "run_001",
  "status": "COMPLETED",
  "progress": 100
}
```

---

## Get Questions

GET

```
/questions
```

Response

```json
[
  {
    "questionId": "question_001",
    "paperId": "paper_001",
    "page": 3,
    "questionText": "Find x...",
    "chapter": "Algebra",
    "difficulty": "Medium"
  }
]
```

---

## Review

POST

```
/reviews
```

Request

```json
{
  "predictionId": "prediction_001",
  "approved": true
}
```