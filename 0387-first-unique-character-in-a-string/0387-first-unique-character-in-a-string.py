class Solution:
    def firstUniqChar(self, s: str) -> int:
        seen = {}
        for letter in s:
            seen[letter] = seen.get(letter, 0)+ 1
        for i, letter in enumerate(s):
            if seen[letter] == 1:
                return i
        return -1

        