class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return True if set(nums) < nums else False