class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        sorted_s_map = dict(
            sorted(self.counter(s).items(), key=lambda x: x[1])
        )
        difference = len(sorted_s_map) - k
        if difference <= 0:
            return 0
        else:
            return sum(
                [value for value in list(sorted_s_map.values())[:difference]]
            )

    def counter(self, values):
        values_map = {}
        for key in values:
            values_map[key] = values_map.get(key, 0) + 1
        return values_map