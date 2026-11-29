class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        #opt 

        sort = sorted(nums)
        triplets = set()

        for i in range(len(sort)):

            start, end = i + 1, len(sort) - 1

            while start < end:

                if sort[start] + sort[end] > -sort[i]:
                    end -= 1
                    continue

                if sort[start] + sort[end] < -sort[i]:
                    start += 1
                    continue

                triplets.add(tuple([sort[i], sort[start], sort[end]]))
                start += 1
                end -= 1

        return [list(triplet) for triplet in triplets]
