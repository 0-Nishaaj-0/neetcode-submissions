class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        memo = {}

        def dfs(amount):
            if amount in memo:
                return memo[amount]
                
            if amount == 0:
                return 0

            #each recursive calls will return minimum coins needed to make it
            if amount < 0:
                return float("inf")
            
            
            


            currentMinimum = float("inf")
            for denomination in coins:
                result = dfs(amount - denomination) #how many coins needed to make up smaller amount
                currentMinimum = min(currentMinimum,result )
            
            memo[amount] = 1 + currentMinimum
            return memo[amount]
        
        result = dfs(amount)

        if result >= float("inf"):
            return - 1
        return result
        