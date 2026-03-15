"""3
count repetition
list1 = [4, 2, 1, 2, 3, -1, 3, 2, 2] -> { 1: 1, 2: 4, 3: 2, 4: 1, -1: 1}
"""
list2 = [4, 2, 1, 2, 3, -1, 3, 2, 2]
def get_count(list1: list) -> dict:
    """:param list1: list of numbers
    :return: dict { <number>: <how many times appear> }"""
    count1 = {}
    for num in list1:
        count1[num] = list1.count(num)
    return count1
print(get_count(list2))