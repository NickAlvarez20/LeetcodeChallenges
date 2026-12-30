from datetime import datetime

class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        # Convert the time strings to datetime objects
        startTime = datetime.strptime(startTime, "%H:%M:%S")
        endTime = datetime.strptime(endTime, "%H:%M:%S")

        # Subtract start from end time
        finalTime = endTime - startTime

        # Get time difference in seconds
        return int(finalTime.total_seconds())
        