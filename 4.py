dict1 = {"apple":5, "banana":6, "kiwi":4}
"""-> {5:"apple", 6:"banana", 4:"kiwi"}"""

def reverse_dict(dict1: dict) -> dict:
    """:param dict1: {<word>: <number> ... }
    :return: dict { <number>: <word> }
    """
    dict2 = {}
    for key, value in dict1.items():
        dict2[value] = key
    return dict2
print(reverse_dict(dict1))
