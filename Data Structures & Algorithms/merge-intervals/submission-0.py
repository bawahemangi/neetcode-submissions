class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res=[]
        intervals.sort()
        for i in range(len(intervals)):
            if not res or res[-1][1]< intervals[i][0]:
                res.append(intervals[i])
            else:
                res[-1][1]=max(intervals[i][1],res[-1][1])

        return res
