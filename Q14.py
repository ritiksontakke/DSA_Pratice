# Group Anagrams
# Medium
# Topics
# Company Tags
# Hints
# Given an array of strings strs, group all anagrams together into sublists. You may return the output in any order.

# An anagram is a string that contains the exact same characters as another string, but the order of the characters can be different.

# Example 1:

# Input: strs = ["act","pots","tops","cat","stop","hat"]

# Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]
# Example 2:

# Input: strs = ["x"]

# Output: [["x"]]
# Example 3:

# Input: strs = [""]

# Output: [[""]]
strs = ["act","pots","tops","cat","stop","hat"]

class Solution:
    def groupAnagrams(self, strs: list[str]):

        seen = {}

        for str1 in strs:
            key = "".join(sorted(str1))

            if key not in seen:
                seen[key] = []
            seen[key].append(str1)
        return list(seen.values())

sol = Solution()
print(sol.groupAnagrams(strs))
        