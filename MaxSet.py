def max_independent_set(nums):
    n = len(nums)
    if max(nums) < 0 or max(nums) == 0:
        return []
    cache = [0 for x in range(n + 1)]
    take = [False for x in range(n + 1)]
    for i in range(n + 1):
        if i == 0:
            cache[i] = 0
        elif i == 1:
            cache[i] = nums[0]
            take[i] = True
        else:
            take_val = nums[i - 1] + cache[i - 2]
            skip_val = cache[i - 1]

            if take_val > skip_val:
                cache[i] = take_val
                take[i] = True
            else:
                cache[i] = skip_val
    result = []
    i = n
    while i >= 1:
        if take[i]:
            result.append(nums[i - 1])
            i -= 2
        else:
            i -= 1

    return result[::-1]

# nums = [7,2,5,8,6]
# print(max_independent_set(nums))
