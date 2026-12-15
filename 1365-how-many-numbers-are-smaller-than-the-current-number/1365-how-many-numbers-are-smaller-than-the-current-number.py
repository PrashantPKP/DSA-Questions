class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        val = sorted(nums)
        result = []
        for i in range(len(nums)):
            index = val.index(nums[i])
            result.append(index)
        return result