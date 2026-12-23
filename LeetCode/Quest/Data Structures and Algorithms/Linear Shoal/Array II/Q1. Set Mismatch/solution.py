class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        nums.sort()
        double = 0
        miss = 0
        for index in range(len(nums)):
            if index + 1 in nums:
                if nums.count(index + 1) > 1:
                    double = index + 1
            else:
                miss = index + 1
            if miss != 0 and double != 0:
                break
        return [double, miss]