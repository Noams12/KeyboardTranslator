from mappings.layouts import ENGLISH_ROWS, HEBREW_ROWS

def create_hebrew_to_english():
    mapping = {}

    for english_row, hebrew_row in zip(ENGLISH_ROWS, HEBREW_ROWS):
        for english_char, hebrew_char in zip(english_row, hebrew_row):
            mapping[hebrew_char] = english_char

    return mapping


hebrew_to_english = create_hebrew_to_english()

def create_english_to_hebrew():
    mapping = {}

    for english_row, hebrew_row in zip(ENGLISH_ROWS, HEBREW_ROWS):
        for english_char, hebrew_char in zip(english_row, hebrew_row):
            mapping[english_char] = hebrew_char

    return mapping


english_to_hebrew = create_english_to_hebrew()

