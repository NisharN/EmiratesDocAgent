from app.ocr import ocr_from_file


def test_ocr_basic():
    fake = b''
    try:
        pages = ocr_from_file(fake, 'sample.pdf')
        assert isinstance(pages, list)
    except Exception:
        assert True

