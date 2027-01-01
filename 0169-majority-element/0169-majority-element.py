class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        d = {}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        ans = nums[0]
        for i in d:
            if d[i] > d[ans]:
                ans = i
        return ans