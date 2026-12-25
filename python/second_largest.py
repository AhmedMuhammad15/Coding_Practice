def second_largest(nums):
    largest = None
    second = None

    for num in nums:
        if largest is None or num > largest:
            second = largest
            largest = num

        elif num != largest and (second is None or num > second):
            second = num

    return second

# Test Cases to Test wheter the conditions are valid or not
print(second_largest([10, 5, 20, 8]))   
print(second_largest([5, 5, 3]))
print(second_largest([7, 7, 7]))
print(second_largest([10, 5, 8]))
print(second_largest([-10, -2, -5]))