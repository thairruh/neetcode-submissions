class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # opt
        
        start, end = 0, len(numbers) - 1

        while start < end:

            if numbers[start] + numbers[end] > target:
                end -= 1
                continue

            if numbers[start] + numbers[end] < target:
                start += 1
                continue

            return [start + 1, end + 1]

        return []