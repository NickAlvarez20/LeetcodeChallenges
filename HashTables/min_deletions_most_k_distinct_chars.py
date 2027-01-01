from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # use freq counter
        freq_dict = Counter(s)
        sorted_counts = sorted(freq_dict.values())
        n = len(sorted_counts)
        d = n - k
        if d <= 0:
            return 0
        return sum(sorted_counts[:d])
