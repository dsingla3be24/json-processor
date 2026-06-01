# Python JSON Processing Project

## Overview
This lightweight Python project provides a simple way to **process JSON data**. It includes:
- A core processor that can optionally use **pandas** for data manipulation.
- A **Flask** (and also FastAPI) API exposing a `/process` endpoint.
- A **CLI** script for batch JSON processing.
- Example input/output JSON files.

## Features
- Pure‑Python core logic (`app/processor.py`).
- Optional pandas integration – works even if pandas is not installed.
- Two API options:
  - **Flask** (`app/main.py`)
  - **FastAPI** (`app/main_fastapi.py`)
- Command‑line interface (`cli/run.py`).
- Ready for GitHub push with a `README`, `LICENSE`, and `.gitignore`.

## Setup
```bash
# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # on macOS/Linux
# Install dependencies
pip install -r requirements.txt
```

## Running the CLI
```bash
python cli/run.py data/sample_input.json -o data/sample_output.json
```

## Running the API
### Flask
```bash
python -m app.main
# The service will be available at http://0.0.0.0:8000/process
```

### FastAPI
```bash
uvicorn app.main_fastapi:app --host 0.0.0.0 --port 8000
# Access the same endpoint at http://0.0.0.0:8000/process
```

## Testing the API
```bash
curl -X POST http://localhost:8000/process \
     -H "Content-Type: application/json" \
     -d @data/sample_input.json
```

## License
MIT – see the `LICENSE` file.
