class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        curr_c = 0
        
        for i in range(k):
            if s[i] in "aeiou":
                curr_c += 1

        max_c = curr_c
        
        for i in range(k, len(s)):
            l = s[i - k]
            r = s[i]

            if l in "aeiou":
                curr_c -= 1
            if r in "aeiou":
                curr_c += 1
            
            max_c = max(max_c, curr_c)

        return max_c
            

            
