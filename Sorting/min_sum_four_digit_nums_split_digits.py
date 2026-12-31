class Solution:
    def minimumSum(self, num: int) -> int:
        # split the num and then sort it
        split_sorted = sorted(list(str(num)))
        final_sum = int(split_sorted[0] + split_sorted[2]) + int(
            split_sorted[1] + split_sorted[3]
        )
        return final_sum
