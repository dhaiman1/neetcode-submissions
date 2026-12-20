class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hmap1 = {}
        hmap2 = {}
        for char in s:
            hmap1[char] = hmap1.get(char, 0) + 1
        for char in t:
            hmap2[char] = hmap2.get(char, 0) + 1
        return hmap1 == hmap2