class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        o = {}

        for i in range(len(arr)):
            if arr[i] in o:
                o[arr[i]] += 1
            else:
                o[arr[i]] = 1

        return len(o) == len(set(o.values()))
