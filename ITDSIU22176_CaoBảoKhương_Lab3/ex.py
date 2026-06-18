from functools import reduce
from collections import defaultdict

def shuffle(mapped_data):
    grouped = defaultdict(list)
    for key, value in mapped_data:
        grouped[key].append(value)
    return grouped

# Exercise 1: Count occurrences of each word
def ex1_word_count(text):
    words = text.split()
    mapped = map(lambda w: (w, 1), words)
    grouped = shuffle(mapped)
    return {k: reduce(lambda x, y: x + y, v) for k, v in grouped.items()}

# Exercise 2: Sum of all elements in a list of lists
def ex2_sum_nested(nested_list):
    flat_list = [item for sublist in nested_list for item in sublist]
    mapped = map(lambda x: x, flat_list)
    return reduce(lambda x, y: x + y, mapped)

# Exercise 3: Distribution of word lengths
def ex3_word_length_dist(text):
    words = text.split()
    mapped = map(lambda w: (len(w), 1), words)
    grouped = shuffle(mapped)
    return {k: reduce(lambda x, y: x + y, v) for k, v in grouped.items()}

# Exercise 4: Count occurrences of unique elements
def ex4_unique_elements(lst):
    mapped = map(lambda x: (x, 1), lst)
    grouped = shuffle(mapped)
    return {k: reduce(lambda x, y: x + y, v) for k, v in grouped.items()}

# --- Test Cases ---
if __name__ == "__main__":
    sample_text = "data science is big data and python is python"
    nested = [[1, 2, 3], [4, 5], [6]]
    elements_list = ['a', 'b', 'a', 'c', 'b', 'a']

    print("Ex1:", ex1_word_count(sample_text))
    print("Ex2:", ex2_sum_nested(nested))
    print("Ex3:", ex3_word_length_dist(sample_text))
    print("Ex4:", ex4_unique_elements(elements_list))