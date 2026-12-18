class Solution:
    def arrangeCoins(self, n: int) -> int:
        count = 0
        for i in range(n //2 + n % 2):
            n -= (i + 1)
            if n >= 0:
                count += 1
            else:
                break
        return count
