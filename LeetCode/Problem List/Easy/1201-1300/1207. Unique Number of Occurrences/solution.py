from collections import Counter


class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        values = [value for value in Counter(arr).values()]
        return True if len(values) == len(set(values)) else False


class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        map_values = {}
        for num in arr:
            map_values[num] = map_values.get(num, 0) + 1
        return len(map_values.values()) == len(set(map_values.values()))

from collections import Counter


class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        values = Counter(arr).values()
        return len(values) == len(set(values))