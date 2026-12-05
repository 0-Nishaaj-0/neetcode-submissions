

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #left is buy, right is sell
        l,r = 0, 1
        profitMax = 0
        profit = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                profitMax = max(profitMax, profit)
            else:
                l = r
            r += 1
        return profitMax


