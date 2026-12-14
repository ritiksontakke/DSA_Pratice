# Top K Frequent Elements
# Medium
# Topics
# Company Tags
# Hints
# Given an integer array nums and an integer k, return the k most frequent elements within the array.

# The test cases are generated such that the answer is always unique.

# You may return the output in any order.

# Example 1:

# Input: nums = [1,2,2,3,3,3], k = 2

# Output: [2,3]
# Example 2:

# Input: nums = [7,7], k = 1

# Output: [7]

nums = [1,2,2,3,3,3]
k = 2

class Solution:
    def topKFrequent(self, nums: list[int], k: int):

        cnt = {}

        for num in nums:
            cnt[num] =1 + cnt.get(num,0)

        arr = []

        for num ,ct in cnt.items():
            arr.append([ct,num])
        arr.sort()

        res = []

        while len(res) < k:
            res.append(arr.pop()[1])
            res.sort()
        return res
    

s = Solution()
print(s.topKFrequent(nums,k))




        