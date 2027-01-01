class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        result = []

        for i in range(len(nums)):
            result.insert(index[i], nums[i])

        return result
