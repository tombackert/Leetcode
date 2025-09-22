

class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True

        for i in range(len(flowerbed)):
            empty_left_plot = i == 0 or flowerbed[i - 1] == 0
            empty_right_plot = i == len(flowerbed) - 1 or flowerbed[i + 1] == 0
            if flowerbed[i] == 0 and empty_left_plot and empty_right_plot:
                flowerbed[i] = 1
                n -= 1
                if n == 0:
                    return True

        return False
