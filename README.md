## UAE Document Intelligence Agent — MVP

Quick local MVP to ingest scanned PDFs/images, run OCR, extract visa/passport fields, validate, and return JSON with confidence.

### Run (Docker-compose)

1. Build & start:

   ```bash
   docker-compose up --build
   ```

2. Backend API (default): [http://localhost:8000](http://localhost:8000)

   - POST `/extract/file` -> multipart form file `file`

3. Frontend: [http://localhost:3000](http://localhost:3000)

### Tests

```bash
# inside backend container or local venv
pytest backend/tests
```

### Notes

- This scaffold uses Tesseract (docker image) for OCR and Qdrant by default in docker-compose. Modify `app/rag_engine.py` to switch vector DB.

