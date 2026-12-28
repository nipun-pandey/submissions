class Solution:
    def check(self, nums: list[int]) -> bool:
        n = len(nums)
        if n == 1:
            return True
        i = 0
        while i < n-1 and nums[i]<=nums[i+1]:
            i+=1
        if i+1==n:
            return True
        j = i+1
        while j < n-1 and nums[j]<=nums[j+1]:
            j+=1
        if j+1 == n:
            if nums[j]<=nums[0]:
                return True 
            else:
                return False
        else: 
            return False
    