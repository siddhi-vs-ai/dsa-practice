def two_sum(nums, target):
    # remember numbers we have already seen
    seen = {}

    for i, num in enumerate(nums):
        need = target - num

        # if the needed number is in seen, we found the pair
        if need in seen:
            return [seen[need], i]

        seen[num] = i

    return []


print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
