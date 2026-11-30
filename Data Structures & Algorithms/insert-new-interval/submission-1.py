class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort()

        res = [intervals[0]]

        for i in range(1, len(intervals)):
            start, end = intervals[i]
            if start <= res[-1][1]:
                res[-1][1] = max(end, res[-1][1])
            else:
                res.append(intervals[i])
        return res