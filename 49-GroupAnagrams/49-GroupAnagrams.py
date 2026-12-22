# Last updated: 12/22/2026, 3:34:10 PM
1class Solution:
2    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
3        freq = {}
4        for word in strs:
5            if "".join(sorted(word)) in freq:
6                freq.get("".join(sorted(word))).append(word)
7            else:
8                freq["".join(sorted(word))] = [word]
9
10            
11        return list(freq.values())