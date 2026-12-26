class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        left = 0
        for i in range(1, len(prices)):
            profit = prices[i] - prices[left]
            while profit < 0 and left < i:
                left += 1
            maxProfit = max(maxProfit, profit)
        return maxProfit