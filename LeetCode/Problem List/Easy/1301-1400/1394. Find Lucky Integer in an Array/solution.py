class Solution:
    def findLucky(self, arr: list[int]) -> int:
        map_nums = {}
        result = []
        for num in arr:
            map_nums[num] = map_nums.get(num, 0) + 1
        for num, value in map_nums.items():
            if num == value:
                result.append(num)
        return max(result) if result else -1