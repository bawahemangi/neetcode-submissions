class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur=0
        mx=nums[0]
        for n in nums:
            cur=max(n,n+cur)
            mx=max(mx,cur)
        return mx
