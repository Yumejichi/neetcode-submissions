from heapq import heappush, heappop
"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        minHeap = []

        intervals.sort(key = lambda x: x.start)

        for interval in intervals:
            if minHeap and interval.start >= minHeap[0]:
                heappop(minHeap)
            heappush(minHeap, interval.end)
        return len(minHeap)