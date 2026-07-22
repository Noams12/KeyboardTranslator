from translator import translate_text

def test_hebrew_to_english():
    result = translate_text("יקךךם", "hebrew_to_english")

    assert result == "hello"