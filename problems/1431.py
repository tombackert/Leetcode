
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        maxC = max(candies)
        res = []
        for i in range(len(candies)):
            res.append(candies[i] + extraCandies >= maxC)
        return res
