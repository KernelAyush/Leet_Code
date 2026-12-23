class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = {}
        for words in strs:
            count = [0] * 26
            for letter in words:
                index = ord(letter)-ord("a")
                count[index] += 1
            key = tuple(count)
            if key not in group:
                group[key] = []
            group[key].append(words)
        return list(group.values())