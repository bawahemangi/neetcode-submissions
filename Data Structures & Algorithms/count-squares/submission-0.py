class CountSquares:

    def __init__(self):
        self.points=Counter()

    def add(self, point: List[int]) -> None:
        x,y=point
        self.points[(x,y)]+=1

    def count(self, point: List[int]) -> int:
        x,y=point
        t=0
        for (x1,y1),freq in self.points.items():
            if x==x1 or y==y1:
                continue
            if abs(x-x1)!=abs(y-y1):
                continue
            p1,p2=(x,y1),(x1,y)
            t+=freq*self.points[p1]*self.points[p2]
        return t
        
