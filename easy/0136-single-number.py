# 136. Single Number
# Difficulty: Easy
# https://leetcode.com/problems/single-number/
# Runtime: 5 ms | Memory: 21.8 MB

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        seen = set()
        for num in nums:
            if num in seen:
                seen.remove(num)
            else:
                seen.add(num)
        return seen.pop()
