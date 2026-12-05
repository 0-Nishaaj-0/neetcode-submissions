import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        
        #maintian the heap of size k. in a min heap

        while (len(nums) > k): #get heap to be of sizek
        #in a min heap the root becomes the kth largest 
            heapq.heappop(nums)

        return nums[0]

