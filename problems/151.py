class Solution:
    def reverseWords(self, s: str) -> str:
        n = s.split()
        l, r = 0, len(n) - 1
        while l < r:
            n[l], n[r] = n[r], n[l]
            l += 1
            r -= 1

        return " ".join(n)
