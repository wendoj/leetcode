# 136. Single Number
# Difficulty: Easy
# https://leetcode.com/problems/single-number/
# Runtime: 8 ms | Memory: 21.7 MB

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen = {}
        for num in nums:
            seen[num] = seen.get(num, 0) + 1
        return min(seen.items(), key=lambda a: a[1])[0]
