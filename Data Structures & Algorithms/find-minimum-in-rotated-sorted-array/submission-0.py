class Solution:
    def findMin(self, nums: List[int]) -> int:
        #do binary search until nums[mid] < nums[mid + 1] AND 
        #                       nums[mid] < nums[mid - 1]

        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] < nums[mid + 1] and nums[mid] < nums[mid - 1]:
                return nums[mid]

            elif nums[l] < nums[mid]:
                l = mid + 1

            elif nums[mid] < nums[r]:
                r = mid - 1
        