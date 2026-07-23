from mappings.layouts import ENGLISH_LAYOUT, HEBREW_LAYOUT


def create_hebrew_to_english():
    mapping = {}

    for english, hebrew in zip(ENGLISH_LAYOUT, HEBREW_LAYOUT):
        mapping[hebrew] = english

    return mapping


hebrew_to_english = create_hebrew_to_english()

def create_english_to_hebrew():
    mapping = {}

    for english, hebrew in zip(ENGLISH_LAYOUT, HEBREW_LAYOUT):
        mapping[english] = hebrew

    return mapping


english_to_hebrew = create_english_to_hebrew()

print(hebrew_to_english)
print(english_to_hebrew)