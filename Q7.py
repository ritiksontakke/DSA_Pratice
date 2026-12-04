# Contains Duplicate
# Easy
# Topics
# Company Tags
# Hints
# Given an integer array nums, return true if any value appears more than once in the array, otherwise return false.

# Example 1:

# Input: nums = [1, 2, 3, 3]

# Output: true

# Example 2:

# Input: nums = [1, 2, 3, 4]

# Output: false

nums = [1, 2, 3]

def hashDuplicate(nums:list[int]):

    seen = set()

    for num in nums:

        if num in seen:
            return True
        seen.add(num)
    return False

n = hashDuplicate(nums)
print(n)