class Solution:
    def numberOfLines(self, widths: List[int], s: str) -> List[int]:
        string_count = 1
        current_width = 0
        for char in s:
            char_width = widths[ord(char) - 97]
            if (current_width + char_width) > 100:
                current_width = char_width
                string_count += 1
            else:
                current_width += char_width
        return [string_count, current_width]