class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        t=0
        globalmax,globalmin=nums[0],nums[0]
        cur_min,cur_max=0,0
        for n in nums:
            cur_max=max(n,cur_max+n)
            cur_min=min(n,cur_min+n)
            t+=n
            globalmax=max(globalmax,cur_max)
            globalmin=min(globalmin,cur_min)
        if globalmax<0:
            return globalmax
        return max(globalmax,t-globalmin)