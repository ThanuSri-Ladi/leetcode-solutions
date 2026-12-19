class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d={}
        for i in range(len(nums)):
            dif=target-nums[i]
            if dif in d:
                return[d[dif],i]
            d[nums[i]]=i  