class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        sort_seats = sorted(seats)
        sort_students = sorted(students)

        final_sum = [abs(x - y) for x, y in zip(sort_seats, sort_students)]

        return sum(final_sum)
