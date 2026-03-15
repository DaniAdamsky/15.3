"""
1
["apple","banana","kiwi","grape","kiwi"] -> {"apple":5, "banana":6, "kiwi":4, "grape":5 }
"""
list1 = ["apple","banana","kiwi","grape","kiwi"]
def get_len_word(list1: list) -> dict:

    """:param list1: list of words
    :return: dict { <word>: <how many letters (len) > }"""

    x = {}
    for food in list1:
        x[food] = len(food)
    return x
print(get_len_word(list1))
    #for food in list1:
        #x = dict.fromkeys(list1, len(food))
        #return x

   # pass


#2
grades = {"Tom":80, "Anna":95, "John":70} #-> (Anna , 95)

def get_max(dict1: dict) -> tuple:
    """
    :param dict1: {<name>: <grade> ... }
    :return: (<name>, <grade>) of the max student
    """
    max_grade = 0
    tuple1 = ()
    for key, value in dict1.items():
        if value > max_grade:
            max_grade = value
            tuple1 = (key, max_grade)
    return tuple1
print(get_max(grades))
