# Past Paper AI Backend

A Python/FastAPI backend for processing academic past-paper PDFs, extracting question content, organizing question metadata, and making the resulting questions available through REST endpoints.

## Capabilities in the codebase

- Upload a PDF for processing.
- Extract text from digitally generated PDF pages with PyMuPDF.
- Route pages without extractable text through the OCR service; Tesseract can be configured through `TESSERACT_PATH`.
- Work with question, page, metadata, classification, and segmentation modules.
- Retrieve questions, search question text and metadata by keyword, and request TF-IDF/cosine-similarity results.
- Retrieve processing statistics.
- Explore the API through FastAPI's generated Swagger UI.

The repository also contains dedicated modules and tests for classification, ingestion, metadata, OCR, segmentation, and similarity. Actual extraction and classification quality should be evaluated against reviewed sample papers; this README does not claim an accuracy score.

## Technology

- Python
- FastAPI and Uvicorn
- Pydantic
- PyMuPDF
- Tesseract OCR / pytesseract
- scikit-learn and supporting scientific Python packages
- pytest

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/Muhammad-Farhan-Rao/past-paper-AI.git
cd past-paper-AI
```

### 2. Create a virtual environment

**Windows PowerShell**
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure OCR

Copy `.env.example` to `.env` and set the path to your Tesseract executable when it is not available through the system PATH.

Example on Windows:

```env
TESSERACT_PATH=C:\\Program Files\\Tesseract-OCR\\tesseract.exe
ENV=development
LOG_LEVEL=INFO
API_VERSION=v1
```

Tesseract is an external system dependency; installing the Python packages alone does not install the Tesseract executable.

### 5. Run the API

```bash
uvicorn app.main:app --reload
```

Then open:

- API root: `http://127.0.0.1:8000/`
- Health check: `http://127.0.0.1:8000/health`
- Swagger UI: `http://127.0.0.1:8000/docs`

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API status message |
| GET | `/health` | Health check |
| GET | `/questions` | Retrieve extracted questions; optional `pdf` query parameter |
| GET | `/search?keyword=...` | Search question text and metadata |
| GET | `/question/{question_number}` | Retrieve a question by its main question number |
| GET | `/similar/{question_number}` | Find similar questions using TF-IDF and cosine similarity |
| GET | `/stats` | Return question statistics |
| POST | `/upload` | Upload and process a PDF |

For the upload endpoint, send the PDF as a multipart form field named `file`.

## Tests

Run the test suite from the repository root:

```bash
pytest
```

The test tree is organized around classification, ingestion, metadata, OCR, segmentation, and similarity. Run the suite in a configured environment before relying on a deployment or accuracy claim.

## Repository layout

```text
app/
  api/
  classification/
  config/
  core/
  database/
  domain/
  exceptions/
  ingestion/
  metadata/
  models/
  resources/
  schemas/
  segmentation/
  services/
  similarity/
  utils/
data/
datasets/
docs/
tests/
Dockerfile
Dockerfile.test
requirements.txt
```

## Engineering notes

- Keep source PDFs and extracted question records traceable.
- Validate uploads and file handling before deploying this API to an untrusted public environment.
- Compare extraction and classification output with teacher-reviewed ground truth before publishing model-quality metrics.
- Treat the architecture and status documents as design documentation; verify that the deployed integration matches the current implementation.

## Author

**Muhammad Farhan**  
Software Engineering Student · Python · FastAPI · AI/ML
