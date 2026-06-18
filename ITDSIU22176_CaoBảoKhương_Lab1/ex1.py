import re
from collections import Counter

def exercise_1(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words)

sample_text = "Hello Khương! Big Data Analytics is fun. Let's process some data, big data!"
print("Exercise 1 - Word Count Results:")
print(exercise_1(sample_text))