class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #if the nextitem is smaller
            #move both left and right pointer right
        #if the next item is bigger 
          #record diffference. currMax = max(currMax, difference)
          #move the left pointer to the right pointer and move right pointer one over


        currMax = 0

        buy = 0
        sell = buy + 1

        while sell in range(len(prices)):
            if prices[buy] > prices[sell]:
                buy = sell
                sell+=1
            else:
                currMax = max(currMax, prices[sell]- prices[buy])
                sell += 1 # see if we can get more profit
        return currMax