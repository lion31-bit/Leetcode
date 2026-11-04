class Solution:
    def totalFruit(self, nums: list[int]) -> int:
        has = {}
        left = 0
        right = 0
        maxi = 0
        while right < len(nums):
            has[nums[right]] = has.get(nums[right], 0) + 1
            while len(has) > 2:
                has[nums[left]] -= 1
                if has[nums[left]] == 0:
                    del has[nums[left]]
                left += 1

            maxi = max(maxi, right - left + 1)
            right += 1
        return maxi