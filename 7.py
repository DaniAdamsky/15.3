
list1 = ["apple","banana","avocado","blueberry","apricot","corn"]

"""-> {
    "a": ["apple","avocado","apricot"],
    "b": ["banana","blueberry"],
    "c": ["corn"]
}"""

def group_by_letter(words: list) -> dict:
    """
    :param words: list of words
    :return: dictionary where:
             key = first letter of the word
             value = list of all words that start with that letter"""
    dict1 = {}

    for word in words:
        if word[0] not in dict1:
            dict1[word[0]] = [word]
        else:
            dict1[word[0]].append(word)

    return dict1

print(group_by_letter(list1))
