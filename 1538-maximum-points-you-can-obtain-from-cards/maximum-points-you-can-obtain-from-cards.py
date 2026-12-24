class Solution:
    def maxScore(self, nums: list[int], k: int) -> int:
        rs,ls=0,0
        n=len(nums)
        maxi=0
        for i in range(0,k):
            ls+=nums[i]
        maxi=ls
        r_in=n-1
        for i in range(k-1,-1,-1):
            ls-=nums[i]
            rs+=nums[r_in]
            maxi=max(maxi,ls+rs)
            r_in-=1
        return maxi
        