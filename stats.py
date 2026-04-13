def get_word_count(text):
    return len(text.split())


def get_character_count(text):
    character_count = {}
    for char in text.lower():
        if not char.isalpha():
            continue
        if char in character_count:
            character_count[char] += 1
        else:
            character_count[char] = 1
    return character_count


def sort_character_count(character_count):
    sorted_character_count = sorted(
        character_count.items(), key=lambda x: x[1], reverse=True
    )
    return sorted_character_count
