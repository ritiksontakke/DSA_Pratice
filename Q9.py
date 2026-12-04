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

def groupAnagrams(strs:list[str]):

    group = {}

    for st in strs:
        key = "".join(sorted(st))

        if key not in group:
            group[key] =[]
        group[key].append(st)
    return list(group.values())

g = groupAnagrams(strs)
print(g)