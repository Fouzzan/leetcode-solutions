# Last updated: 12/22/2026, 10:35:38 AM
1class Solution:
2    def containsDuplicate(self, nums: list[int]) -> bool:
3        elements = set()
4
5        for num in nums:
6            if num in elements:
7                return True
8            else:
9                elements.add(num)
10        return False
11        