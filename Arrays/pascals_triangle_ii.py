class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        result = []
        curr_row = []

        for i in range(rowIndex + 1):
            curr_row = [1] * (i + 1)
            for j in range(1, i):
                curr_row[j] = result[i - 1][j - 1] + result[i - 1][j]
            result.append(curr_row)

        return result[rowIndex]
