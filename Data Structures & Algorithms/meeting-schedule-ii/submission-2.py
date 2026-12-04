"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        starts = sorted(interval.start for interval in intervals)
        ends = sorted(interval.end for interval in intervals)
        res = 0
        start, end = 0, 0
        rooms = 0

        while start < len(intervals):
            if starts[start] < ends[end]:
                rooms += 1
                res = max(res, rooms)
                start += 1
            else:
                rooms -= 1
                end += 1
        return res

