class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        print(nums)
        #lopp through array
        #double pointer. check if adjacent element equal
        #if yes return true, otherise advance pointer
        #if we manage to get outside the loop return false

        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]:
                return True
        return False

        