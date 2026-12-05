class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        #naive approach sort the array nlogn + n sort and 

        heapq.heapify(nums)

        while len(nums)>k:
            heapq.heappop(nums)

        if nums:
            return nums[0]