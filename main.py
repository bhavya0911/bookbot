from stats import get_num_words, get_number_character, sorting
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    num_words = get_num_words(path)
    listing = get_number_character(path)
    sorted_list = sorting(listing)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_list:
        if item["char"].isalpha():
            char = item["char"]
            count = item["count"]
            print(f"{char}: {count}")
    print("============= END ===============")

main()