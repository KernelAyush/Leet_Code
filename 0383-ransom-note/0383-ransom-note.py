from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        dict_a = Counter(ransomNote)
        dict_b = Counter(magazine)

        for letter in ransomNote:
            if dict_b[letter] < dict_a[letter]:
                return False
        return True