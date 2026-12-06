# Dynamic Programming
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = prices[0]
        profit = 0
        for sell in prices:
            profit = max(profit, sell - lowest)
            lowest = min(lowest, sell)
        return profit