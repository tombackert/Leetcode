class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        p = 0
        if s == "":
            return True

        for i in range(len(t)):
            if p < len(s):
                if t[i] == s[p]:
                    p += 1

        return p == len(s)
