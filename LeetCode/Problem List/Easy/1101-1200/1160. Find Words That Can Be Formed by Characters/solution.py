class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        result = 0
        map_chars = {}

        for char in chars:
            map_chars[char] = map_chars.get(char, 0) + 1

        for word in words:
            current_map_chars = map_chars.copy()
            bad_word = False
            for char in word:
                if char not in current_map_chars or current_map_chars[char] <= 0:
                    bad_word = True
                    break
                current_map_chars[char] -= 1
            if not bad_word:
                result += len(word)
        return result


class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        result = 0
        for word in words:
            for char in word:
                if word.count(char) <= chars.count(char):
                    pass
                else:
                    break
            else:
                result += len(word)
        return result

chars = "atach"
words = ["cat","bt","hat","tree"]

test = Solution()
print(test.countCharacters(words=words, chars=chars))