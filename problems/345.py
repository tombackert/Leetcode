class Solution:
    def reverseVowels(self, s: str) -> str:
        v = set("aeiouAEIOU")
        res = list(s)

        l, r = 0, len(s) - 1

        while l < r:
            while l < r and res[l] not in v:
                l += 1
            while l < r and res[r] not in v:
                r -= 1
            if l < r:
                res[l], res[r] = res[r], res[l]
                l += 1
                r -= 1

        return "".join(res)
