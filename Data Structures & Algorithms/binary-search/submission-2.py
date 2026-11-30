class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = l + (r - l) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target: # search right half
                l = mid + 1

            elif nums[mid] > target: # search left half
                r = mid - 1

        return -1



