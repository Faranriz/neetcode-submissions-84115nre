class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums = sorted(nums)
        for i, num in enumerate(nums):
            j = target - num 
            if j not in nums:
                continue
            else:
                return [i, nums.index(j)]
