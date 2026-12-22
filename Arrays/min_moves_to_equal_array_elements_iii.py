class Solution:
    def minMoves(self, nums: List[int]) -> int:
        counter = 0
        # sort to find the top number
        sorted_nums = sorted(nums, reverse=True)

        for i in range(len(nums)):
            while nums[i] != max(sorted_nums):
                counter += 1
                nums[i] += 1
        return counter
