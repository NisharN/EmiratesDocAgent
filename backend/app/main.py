from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from app.ocr import ocr_from_file
from app.extractor import extract_fields
from app.validators import validate_all


app = FastAPI(title="UAE Doc Intel Agent")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.post('/extract/file')
async def extract_file(file: UploadFile = File(...)):
    content = await file.read()
    pages = ocr_from_file(content, filename=file.filename)
    extracted = extract_fields(pages)
    validated = validate_all(extracted)
    return {"document": file.filename, "pages": len(pages), "extracted": validated}

