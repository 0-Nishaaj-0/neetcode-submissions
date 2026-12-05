class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        L = 0
        R = len(nums) - 1
        M = -1
        while L <= R:
            M = (L+R)//2
            if nums[M] == target:
                return M 
            elif nums[M]> target:
                R = M - 1
            else:
                L = M + 1
        if L > R: # this is implicit if we dont return M 
         return -1
        return M 