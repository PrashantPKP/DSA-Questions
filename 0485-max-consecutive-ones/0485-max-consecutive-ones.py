class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_con= 0
        curr_con =0

        for i in range(len(nums)):
            if nums[i]==1:
                curr_con +=1
                max_con = max(max_con, curr_con)

            else:
                curr_con = 0

        return max_con