class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen={}
        for i,n in enumerate(nums):
            if n not in seen:
                seen[n]=0
            seen[n]+=1
        for key,value in seen.items():
            if value >len(nums)//2:
                return key