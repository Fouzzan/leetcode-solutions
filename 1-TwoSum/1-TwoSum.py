# Last updated: 12/1/2026, 4:23:14 PM
1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        for x in range(0, len(nums)):
4            for y in range(0, len(nums)):
5                if nums[x] + nums[y] == target and x != y:
6                    return [x, y]