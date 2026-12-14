class Solution:
    def jump(self, nums: List[int]) -> int:
        n=len(nums)
        def dfs(i):
            if i==n-1:
                return 0
            mn=float('inf')
            for jump in range(1,nums[i]+1):
                if i+nums[i]<n:
                    res=1+dfs(i+jump)
                    mn=min(mn,res)
            return mn
        return dfs(0)
