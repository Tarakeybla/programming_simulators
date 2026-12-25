class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        count = 0
        for sentens in sentences:
            if len(sentens.split()) > count:
                count = len(sentens.split())
        return count