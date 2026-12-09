class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        #create a helper function to see how long it will take to eat bananas
        #search space is  bananas per hour eating rate

        def calculateBananas(k, piles):
            hours = 0
            for pile in piles:
                hours +=  math.ceil(pile/k)
            
            return hours
        #l and right define search space. minimum 
        L = 1
        R = max(piles) 
        while L<=R:
            M = (L + R) // 2
            
            if calculateBananas(M, piles) <= h:
                ans = M
                R = M - 1
            else:
                L = M + 1
        return ans

        #return ans not M , in summation do hours += hours not hours += hpurs
