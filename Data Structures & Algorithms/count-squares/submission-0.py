class CountSquares:

    def __init__(self):
        self.points = {}
        

    def add(self, point: List[int]) -> None:
        x, y = point
        self.points[(x, y)] = self.points.get((x, y), 0) + 1

    def count(self, point: List[int]) -> int:
        res = 0
        x, y = point

        for (px, py), freq in self.points.items():
            if abs(px - x) == abs(py - y) and px != x:

                if (x, py) in self.points and (px, y) in self.points:
                    res += freq * self.points[(px, y)] * self.points[(x, py)]
        return res

