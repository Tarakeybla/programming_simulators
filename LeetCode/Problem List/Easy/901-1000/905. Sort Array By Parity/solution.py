class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        result = []
        for num in nums:
            if num % 2 == 0:
                result.insert(0, num)
            else:
                result.append(num)
        return result



class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        res = []
        res2 = []
        for num in nums:
            if num % 2 == 0:
                res.append(num)
            else:
                res2.append(num)
        return res+res2
