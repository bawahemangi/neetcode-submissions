class Solution:
    def jump(self, nums: List[int]) -> int:
        j=0
        curr=0
        farthest=0
        for i in range(len(nums)-1):
            farthest=max(farthest,nums[i]+i)

            if i==curr:
                j+=1
                curr=farthest
        return j