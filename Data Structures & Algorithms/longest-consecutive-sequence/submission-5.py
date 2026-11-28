class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # optimized

        length = 0

        hs = set(nums)

        for i in hs:
            
            if i - 1 not in hs:
                total = 1

                while i + 1 in hs:
                    total += 1
                    i += 1
            
                if total > length:
                    length = total

        return length

