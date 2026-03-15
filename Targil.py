"""5

-> {"even":3, "odd":3}"""
nums1 = [1,2,3,4,5,6,7,8,9]
def count_even_odd(nums: list) -> dict:
    """
    :param nums: list of numbers
    :return: dict {"even": count_even, "odd": count_odd}
    """
    even = 0
    odd = 0
    for num in nums:
        if num % 2 == 0:
            even += 1
        elif num % 2 != 0:
            odd += 1
        else:
            pass

    return {"even": even, "odd": odd}
print(count_even_odd(nums1))