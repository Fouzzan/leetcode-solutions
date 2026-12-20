# Last updated: 12/20/2026, 11:04:47 PM
1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        seen = {}
4
5        for i in range(len(nums)):
6            need = target - nums[i]
7
8            if need in seen:
9                return [seen[need], i]
10            
11
12            seen[nums[i]] = i