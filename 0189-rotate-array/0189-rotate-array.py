class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if n == 0:
            return
        k = k % n
        l = []
        for i in range(0, n - k):
            l.append(nums[i])
        for i in range(n - k, n):
            nums[i - n + k] = nums[i]
        for i in range(0, n - k):
            nums[k + i] = l[i]