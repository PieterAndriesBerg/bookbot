import sys

from stats import get_character_count, get_word_count, sort_character_count


def get_book_text(path_to_file):
    with open(path_to_file) as file:
        return file.read()


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)
    word_count = get_word_count(text)
    character_count = get_character_count(text)
    sorted_character_count = sort_character_count(character_count)


    print(f"Analyzing book found at {book_path}...")
    print(f"----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print(f"--------- Character Count -------")
    for char, count in sorted_character_count:
        print(f"{char}: {count}")
    print(f"============= END ===============")


if __name__ == "__main__":
    main()
