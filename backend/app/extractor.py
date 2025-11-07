from typing import List, Dict
import re


EMIRATES_ID_RE = re.compile(r"\b\d{15}\b")
PASSPORT_RE = re.compile(r"\b[A-Z0-9]{6,9}\b")
DATE_RE = re.compile(r"(\d{2}[\/\-]\d{2}[\/\-]\d{2,4})")


def heuristic_extract(pages: List[Dict]) -> Dict:
    full_text = "\n\n".join([p['text'] for p in pages])
    data = {}
    eid = EMIRATES_ID_RE.search(full_text)
    if eid:
        data['emirates_id'] = {"value": eid.group(0), "confidence": 0.9, "source": "heuristic"}
    passport = PASSPORT_RE.search(full_text)
    if passport:
        data['passport_number'] = {"value": passport.group(0), "confidence": 0.85, "source": "heuristic"}
    dates = DATE_RE.findall(full_text)
    if dates:
        data['dates_found'] = {"value": dates, "confidence": 0.7}
    data['applicant_name'] = {"value": None, "confidence": 0.0}
    return data


PROMPT_TEMPLATE = '''
You are an extraction assistant. Given the text below, extract the following fields as JSON: applicant_name, emirates_id (15 digits), passport_number, dob (YYYY-MM-DD), visa_type, issue_date, expiry_date.
Provide confidence for each field between 0 and 1.
Text:
"""
{context}
"""
Respond only with valid JSON.
'''


def extract_fields(pages: List[Dict]) -> Dict:
    heur = heuristic_extract(pages)
    return heur

