class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i,j = 0,0
        n = len(nums)
        while i <= n-1 and j <= n-1:
            if j > i:
                a = nums[i]
                nums[i] = nums[j]
                nums[j] = a
            else:
                j=i
            while i < n and nums[i]!=0:
                i+=1
            while j < n and nums[j]==0:
                j+=1
    