class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        ans = n*(n+1)/2
        for i in nums:
            ans -= i
        return int(ans)