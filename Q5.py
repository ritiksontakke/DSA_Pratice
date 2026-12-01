nums = [1,2,2,3,3,3]
k = 2

# Output: [2,3]

class Solution:

    def freqEle(self,nums:list[int], k: int):

        count = {}

        for num in nums:
            count[num] = 1 + count.get(num,0)

        arr = []

        for num,cnt in count.items():
            arr.append([cnt,num])
        arr.sort()

        while len(count) < k:
            
