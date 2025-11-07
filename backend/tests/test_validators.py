from app.validators import validate_emirates_id, validate_passport_number


def test_emirates_id():
    ok, reason = validate_emirates_id('784-1984-1234567')
    assert not ok

    ok2, _ = validate_emirates_id('784198412345678')
    assert ok2


def test_passport():
    ok, _ = validate_passport_number('A123456')
    assert ok

