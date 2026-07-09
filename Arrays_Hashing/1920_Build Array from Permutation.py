# LeetCode 1920
# Build Array from Permutation
# Pattern: Arrays

from typing import List


class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:

        ans = []

        # nums[i] gives another index
        # nums[nums[i]] gives the value at that index
        for i in range(len(nums)):
            ans.append(nums[nums[i]])

        return ans