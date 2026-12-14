# Products of Array Except Self
# Medium
# Topics
# Company Tags
# Hints
# Given an integer array nums, return an array output where output[i] is the product of all the elements of nums except nums[i].

# Each product is guaranteed to fit in a 32-bit integer.

# Follow-up: Could you solve it in 
# O
# (
# n
# )
# O(n) time without using the division operation?

# Example 1:

# Input: nums = [1,2,4,6]

# Output: [48,24,12,8]
# Example 2:

# Input: nums = [-1,0,1,2,3]

# Output: [0,-6,0,0,0]

nums = [1,2,4,6]

def productExceptSelf(nums:list[int]):

    n = len(nums)

    res = [0] * n
    print(res)

   

    for i in range(n):
        prod = 1

        for j in range(n):
            if i != j:
    
                prod *=nums[j]
            res[i] = prod
        # print(prod)
    return res

p = productExceptSelf(nums)
print(p)