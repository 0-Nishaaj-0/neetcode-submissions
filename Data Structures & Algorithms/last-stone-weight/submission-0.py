class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        for i in range(len(stones)):
            stones[i] = -stones[i]
        
        heapq.heapify(stones)
        
        while len(stones)>1:
            #largest pop
            largest = heapq.heappop(stones)
            #2nd lalrgest pop
            secLargest = heapq.heappop(stones)
            #if equal 
            if largest != secLargest:
                heapq.heappush(stones, largest - secLargest)
        if not stones:
            return 0
        
        return -stones[0]

        