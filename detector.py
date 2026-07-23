def detect_language(text):
    hebrew_count = 0
    english_count = 0

    for char in text:
        if '\u0590' <= char <= '\u05FF':
            hebrew_count += 1
        elif char.isalpha():
            english_count += 1
    if hebrew_count > english_count:
        return "hebrew_to_english"
    else:
        return "english_to_hebrew"

