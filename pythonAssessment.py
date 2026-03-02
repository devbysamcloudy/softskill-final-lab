import re

def count_specific_word(text, search_word):
    text = text.lower()
    search_word = search_word.lower()
    words = text.split()
    count = 0
    for word in words:
        cleaned_word = re.sub(r'[^\w]', '', word)
        if cleaned_word == search_word:
            count += 1
    return count

def identify_most_common_word(text):
    words = re.findall(r'\b\w+\b', text.lower())
    word_count = {}
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    most_common = None
    highest_count = 0
    for word, count in word_count.items():
        if count > highest_count:
            highest_count = count
            most_common = word
    return most_common

def calculate_average_word_length(text):
    words = re.findall(r'\b\w+\b', text)
    total_length = 0
    total_words = len(words)
    for word in words:
        total_length += len(word)
    if total_words == 0:
        return 0.0
    else:
        return total_length / total_words

def count_paragraphs(text):
    paragraphs = text.strip().split("\n\n")
    count = 0
    for paragraph in paragraphs:
        if paragraph.strip() != "":
            count += 1
    return count

def count_sentences(text):
    sentence_endings = re.findall(r'[.!?]', text)
    index = 0
    count = 0
    while index < len(sentence_endings):
        count += 1
        index += 1
    return max(1, count)