from datetime import datetime


def validate_emirates_id(eid: str) -> (bool, str):
    if not eid:
        return False, "missing"
    if len(eid) != 15 or not eid.isdigit():
        return False, "format"
    return True, "ok"


def validate_passport_number(pn: str) -> (bool, str):
    if not pn:
        return False, 'missing'
    if not (6 <= len(pn) <= 9):
        return False, 'length'
    if not pn.isalnum():
        return False, 'chars'
    return True, 'ok'


def parse_date_any(s: str):
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d", "%d/%m/%y"):
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except Exception:
            continue
    return None


def validate_all(extracted: dict) -> dict:
    results = {}
    eid = extracted.get('emirates_id', {}).get('value') if extracted else None
    ok, reason = validate_emirates_id(eid)
    results['emirates_id'] = {"value": eid, "valid": ok, "reason": reason}
    pn = extracted.get('passport_number', {}).get('value') if extracted else None
    ok2, reason2 = validate_passport_number(pn)
    results['passport_number'] = {"value": pn, "valid": ok2, "reason": reason2}
    return results

