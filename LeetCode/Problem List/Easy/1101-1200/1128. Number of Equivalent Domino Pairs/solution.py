import math


class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        count = 0
        dominoes_map = {}
        for domino in dominoes:
            domino = ''.join(map(str, domino))
            if domino in dominoes_map or domino[::-1] in dominoes_map:
                if domino in dominoes_map:
                    dominoes_map[domino] = dominoes_map.get(domino, 0) + 1
                else:
                    dominoes_map[domino[::-1]] = dominoes_map.get(domino[::-1], 0) + 1
            else:
                dominoes_map[domino] = dominoes_map.get(domino, 0) + 1

        for value in dominoes_map.values():
            if value > 1:
                count += math.comb(value, 2)
        return count

dominoes = [[1,2],[2,1],[3,4],[5,6]]
dominoes= [[1,2],[1,2],[1,1],[1,2],[2,2], [2,2]]
dominoes= [[2,1],[1,2],[1,2],[1,2],[2,1],[1,1],[1,2],[2,2]] # 15

test = Solution()
print(test.numEquivDominoPairs(dominoes))