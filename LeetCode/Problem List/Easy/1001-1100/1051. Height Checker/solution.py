class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected = heights[:]
        expected.sort()
        count = 0
        for index in range(len(heights)):
            if heights[index] != expected[index]:
                count += 1
        return count
