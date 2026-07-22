from mappings.keyboard import hebrew_to_english, english_to_hebrew

def translate_text(text, direction):
    result=""
    if direction == "hebrew_to_english":
        mapping = hebrew_to_english
    else:
        mapping = english_to_hebrew

    for char in text:
        if char in mapping :
            result += mapping[char]
        else:
            result += char
    return result

