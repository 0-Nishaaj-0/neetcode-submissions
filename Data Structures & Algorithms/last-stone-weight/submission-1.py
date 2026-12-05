class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        #create a max heap. pop the 2 biggest. if there equal
        #move on sincxe already popped if not equal push back into heap

        for i in range(len(stones)):
            stones[i] = -stones[i]

        heapq.heapify(stones) #max heap

        while len(stones) >= 2:
            largest = -heapq.heappop(stones) #pop root
            second = -heapq.heappop(stones) #pop seconf lrgest

            if second < largest:
                largest = largest - second
                heapq.heappush(stones, -largest)
        if stones:
            return -stones[0]
        return 0

