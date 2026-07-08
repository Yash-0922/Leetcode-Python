# LeetCode 242
# Pattern: Frequency Map

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        freq = {}

        # count characters in first string
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        # remove characters using second string
        for ch in t:
            freq[ch] = freq.get(ch, 0) - 1

        # every count should become zero
        for value in freq.values():
            if value != 0:
                return False

        return True