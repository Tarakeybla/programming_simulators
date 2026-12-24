class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        result = []
        for current_num in nums:
            count = 0
            for diff_num in nums:
                if current_num != diff_num and current_num > diff_num:
                    count += 1
            result.append(count)
        return result