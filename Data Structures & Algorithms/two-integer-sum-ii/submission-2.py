class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l, r = 0, len(numbers) - 1 

        while True:
            mid = int((l + r) / 2)
            if numbers[l] + numbers[mid] == target:
                return [l + 1, mid + 1]
            if numbers[l] + numbers[mid] < target:
                l = mid
            if numbers[l] + numbers[mid] > target:
                r = mid