class Solution:
    def minDeletionSize(self, strs: list[str]) -> int:
        count = 0
        column = []
        if len(strs[0]) == 1:
            return count
        for i in range(len(strs[0])):
            result = []
            for word in strs:
                result.append(word[i])
            column.append(''.join(result))
        print(column)
        
        for i in range(len(column)):
            print(column[i])
            print(''.join(sorted(column[i])))
            if column[i] != ''.join(sorted(column[i])):
                count += 1
        return count
        

class Solution:
    def minDeletionSize(self, strs: list[str]) -> int:
        counter = 0
        for i in zip(*strs):
            print(i)
            if list(i) != sorted(i):
                counter += 1
        return counter

strs = ["rrjk","furt","guzm"]

test = Solution()
print(test.minDeletionSize(strs))