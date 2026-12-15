class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        actual_sum = n*(n+1)//2
        array_sum = sum(nums)
        unique_sum = sum(set(nums))

        duplicate = array_sum -unique_sum 
        missing = actual_sum - unique_sum
        return [duplicate, missing]