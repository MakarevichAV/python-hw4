def isSumTwo(numbers, sum):
    hash_map = set()
    for i in numbers:
        if sum - i in hash_map:
            return True
        hash_map.add(i)
    return False

def maxNegativeRepr(numbers):
    nums = set(numbers)
    res = -1
    for num in nums:
        if num > 0 and -num in nums:
            res = max(res, num)
    return res

