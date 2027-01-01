class Solution:
    def groupThePeople(self, groupSizes: list[int]) -> list[list[int]]:
        n = len(groupSizes)
        # Create a bucket of empty lists to hold people by their required group size
        buckets = [[] for _ in range(n + 1)]
        result = []

        for index, value in enumerate(groupSizes):
            # Add the person's index to the bucket for their group size
            buckets[value].append(index)

            # Once the bucket reaches the required size, move it to result and reset
            if len(buckets[value]) == value:
                result.append(buckets[value])
                buckets[value] = []

        return result
