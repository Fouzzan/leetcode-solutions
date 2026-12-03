# Last updated: 12/3/2026, 12:50:16 PM
1class Solution:
2    def maxProfit(self, prices: list[int]) -> int:
3        profit = 0
4        buy = prices[0]
5        for price in range(len(prices)):
6            
7            buy = min(buy, prices[price])
8            profit = max(profit, prices[price] - buy)
9        return profit
10
11            
12            