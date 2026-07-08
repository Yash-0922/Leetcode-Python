# LeetCode 49
# Pattern: Hash Map

from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for word in strs:

            # sort the word to create a common key
            key = "".join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())


# Time Complexity : O(n * k log k)
# Space Complexity : O(n * k)

# Notes:
# - All anagrams have the same sorted string.
# - Dictionary stores sorted string as key.
# - Return only the grouped values.