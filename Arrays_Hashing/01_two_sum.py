# LeetCode 1 - Two Sum
# Pattern: Hash Map

from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}

        for i, num in enumerate(nums):

            complement = target - num

            # if we have already seen the complement,
            # then we found the answer
            if complement in seen:
                return [seen[complement], i]

            # store current number with its index
            seen[num] = i