# Last updated: 12/3/2026, 1:09:26 PM
1class Solution:
2    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
3        result = []
4        freq = {}
5        for x in nums:
6            if x not in freq:
7                freq[x] = 1
8            else:
9                freq[x] = freq[x] + 1
10        
11
12            
13        for y in range(1, k + 1):
14            print(freq)
15            result.append(max(freq, key = freq.get))
16            freq.pop(max(freq, key = freq.get))
17        return result