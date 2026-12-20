# Last updated: 12/20/2026, 11:08:30 PM
1class Solution:
2    def containsDuplicate(self, nums: list[int]) -> bool:
3        arr = set()
4        for x in nums:
5            if x in arr:
6                return True
7            else:
8                arr.add(x)
9        return False