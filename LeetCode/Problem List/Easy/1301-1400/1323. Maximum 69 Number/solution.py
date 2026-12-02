class Solution:
    def maximum69Number (self, num: int) -> int:
        list_num = list(map(int, str(num)))
        for index in range(len(list_num)):
            if list_num[index] == 6:
                list_num[index] = 9
                break
        return (int(''.join(map(str, list_num))))


class Solution:
    def maximum69Number (self, num: int) -> int:
        s = str(num).replace('6', '9', 1)
        n = int(s)
        return n