import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #create a hashmap of frequency key is digit frequency is number

        counter = {} # (1,3), 5
        for x,y in points:
            counter[(x,y)] = x*x + y*y
        
        #make a tuple where first element is distance and 2nd element s coordinate
        heap = []
        for coord, distance in counter.items():
            #(1,3).  5
            heap.append((distance, coord))
        
        heapq.heapify(heap) # closest at the front 
        output = []
        for n in range(k):
            #assign the tuple to a variable.
            distance, coord = heapq.heappop(heap)
            output.append([coord[0],coord[1]])
        return output
           

        #heapify