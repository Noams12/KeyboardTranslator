def detect_language(text):
    hebrew_count = 0
    english_count = 0

    for char in text:
        if "א" <= char <= "ת":
            hebrew_count += 1
        elif "a" <= char <= "z":
            english_count += 1
    if hebrew_count > english_count:
        return "hebrew"
    else:
        return "english"

