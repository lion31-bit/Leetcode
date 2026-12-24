class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n=len(nums)
        farthest=0
        for i in range(0,n):
            if i>farthest:
                return False
            else:
                farthest=max(farthest,i+nums[i])
        return True
        