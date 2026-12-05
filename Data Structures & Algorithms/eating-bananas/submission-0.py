class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def totalHours(piles, k): #returns how many hours it takes to eat all bananas given a rate
            hours = 0
            for pile in piles:
                hours += math.ceil(pile/k) #how many hours it takes to eat the specifc pile and add it to tunning counter
            return hours

        #create search space where each number represents eating rate per hour
        L = 1
        R = max(piles)
        M = 0
        hours = 0

        while L <= R:
            M = (L+R)//2

            if totalHours(piles, M)<=h:
                answer = M
                R = M - 1
            else: #takes longer than allocated time to eat Bananas at given rate so increase rate
                L = M + 1
        return answer 