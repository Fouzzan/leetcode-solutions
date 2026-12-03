# Last updated: 12/3/2026, 12:24:11 PM
1class Solution:
2    def maxProfit(self, prices: list[int]) -> int:
3        profit = 0
4        buy = prices[0]
5        for x in range(len(prices)):
6            if(prices[x] < buy):
7                buy = prices[x]
8            profit = max(profit, prices[x] - buy)
9        return profit
10
11            
12            