# 128. Longest Consecutive Sequence
# Difficulty: Medium
# https://leetcode.com/problems/longest-consecutive-sequence/
# Runtime: 48 ms | Memory: 36.6 MB

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        best = 0
        for num in num_set:
            if num - 1 not in num_set:
                length = 1
                while num + length in num_set:
                    length += 1
                best = max(best, length)
        return best
