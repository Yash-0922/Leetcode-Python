# LeetCode 217
# Pattern: Hash Set

from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:

        seen = set()

        for num in nums:

            # duplicate found
            if num in seen:
                return True

            seen.add(num)

        return False