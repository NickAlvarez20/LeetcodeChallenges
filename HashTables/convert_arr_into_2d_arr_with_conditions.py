class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        freq = {}
        result = []

        for num in nums:
            # .get(num, 0) returns 0 if num hasn't been seen yet
            row_idx = freq.get(num, 0)

            if row_idx == len(result):
                result.append([])

            result[row_idx].append(num)
            freq[num] = row_idx + 1

        return result
