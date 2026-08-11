# Product Architecture

## System Architecture

```
                    ┌─────────────────────┐
                    │      Next.js        │
                    │  Frontend (UI)      │
                    └──────────┬──────────┘
                               │
                               │ HTTPS
                               ▼
                    ┌─────────────────────┐
                    │       NestJS        │
                    │ Business Backend    │
                    │ Source of Truth     │
                    └──────────┬──────────┘
                               │
                        Internal REST API
                               │
                               ▼
                    ┌─────────────────────┐
                    │      FastAPI        │
                    │ AI Processing       │
                    └──────────┬──────────┘
                               │
                        AI Predictions
                               │
                               ▼
                    ┌─────────────────────┐
                    │     NestJS DB       │
                    └─────────────────────┘
```

---

## Rules

1. Next.js communicates only with NestJS.

2. NestJS is the canonical source of truth.

3. FastAPI performs AI processing only.

4. AI predictions never overwrite business data.

5. Human review is always stored separately.

6. Every question keeps:

- Source Paper
- Page Number
- Processing Run
- Model Version

7. Every AI prediction is versioned.

8. Every uploaded paper remains immutable.

9. Human correction never overwrites AI prediction.

10. FastAPI is an internal service only.