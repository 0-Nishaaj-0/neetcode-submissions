class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L = 0
        R = len(nums) - 1
        M = 0

        while L<=R:
            M = L + (R-L)//2

            if target == nums[M]:
                return M
            elif target < nums[M]:
                R = M - 1
            else:
                L = M + 1
        return -1

