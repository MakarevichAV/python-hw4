def isSumTwo(numbers, sum):
    hash_map = set()
    for i in numbers:
        if sum - i in hash_map:
            return True
        hash_map.add(i)
    return False

def maxNegativeRepr(numbers):
    min_num = min(numbers)
    res = -1
    if min_num >= 0:
        return res
    for i in numbers:
        if i == -min_num:
            res = i
    return res

