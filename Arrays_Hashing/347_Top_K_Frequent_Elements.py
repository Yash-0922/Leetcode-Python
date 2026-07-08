# LeetCode 347
# Pattern: Hash Map + Sorting

from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}

        # count frequency of every number
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # sort according to frequency
        pairs = sorted(freq.items(), key=lambda pair: pair[1], reverse=True)

        ans = []

        # take first k elements
        for i in range(k):
            ans.append(pairs[i][0])

        return ans


# Time Complexity : O(n log n)
# Space Complexity : O(n)

# Notes:
# - First count frequencies.
# - Sort dictionary by frequency.
# - Return only the numbers.
# - Can be optimized using Bucket Sort to O(n).