class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        for i in range(len(nums)):
           if nums[i]==0:
            nums.remove(nums[i])
            nums.append(0)
        return nums
        """
        Do not return anything, modify nums in-place instead.
        """
        