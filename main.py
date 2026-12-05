from stats import word_count, char_count, chars_dict_to_sorted_list

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
        return file_contents

def print_report(file_path, num_words, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    filtered_list = []
    for check in sorted_list:
        check_sympbol = check[0]
        if check_sympbol.isalpha():
            filtered_list.append(check)
    for letter, number in filtered_list:
        print(f"{letter}: {number}")
    print("============= END ===============")

def check_for_book(book_path):
    if len(book_path) != 2:
        raise IndexError("Usage: python3 main.py <path_to_book>")


def main():
    import sys
    book_path = sys.argv
    try:
        check_for_book(book_path)
    except IndexError:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    book_text = get_book_text(file_path)
    num_words = word_count(book_text)
    char_list = char_count(book_text)
    sorted_list = chars_dict_to_sorted_list(char_list)
    print_report(file_path, num_words, sorted_list)
main()
