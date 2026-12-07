class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def calculateHours(rate):
            time = 0
            for pile in piles:
                time += math.ceil(pile/rate)
            #total time it takes to eat all the piles
            return time

    
        L = 1
        R = max(piles) # no point of eating faster than largest pile
        ans = 0
        while L <= R: 

            M = (L + R)//2

            if calculateHours(M) <= h:
                    ans = M
                    R = M - 1
            else:
                    L = M + 1
        return ans



        