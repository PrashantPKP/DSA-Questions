class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        val = sorted(nums)
        count = {}

        for i,num in enumerate(val):
            if num not in count:
                count[num] = i

        return [count[num] for num in nums]