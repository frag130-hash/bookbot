def word_count(book_text):
    words = book_text.split()
    return (len(words))

def char_count(book_text):
    char_count = {}
    low_case = book_text.lower()
    for count in low_case:
        if count not in char_count:
           char_count[count] = 1
        else:
            char_count[count] += 1
    return char_count

def sort_on(char_sorted):
    return char_sorted[1]

def chars_dict_to_sorted_list(char_count):
    char_sorted = []
    for char in char_count:
        char_sorted.append((char, char_count[char]))
    sorted_list = sorted(char_sorted, reverse=True, key=sort_on)
    return sorted_list
