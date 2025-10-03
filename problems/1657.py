class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False

        freq1 = {}
        freq2 = {}

        for i in word1:
            if i in freq1:
                freq1[i] += 1
            else:
                freq1[i] = 1

        for i in word2:
            if i in freq2:
                freq2[i] += 1
            else:
                freq2[i] = 1

        return set(freq1.keys()) == set(freq2.keys()) and sorted(freq1.values()) == sorted(freq2.values())
