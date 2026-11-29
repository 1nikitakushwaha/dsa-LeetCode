class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        count = 0
        ni = len(flowerbed) - 1

        if n == 0:
            return True

        if ni == 0:
            return flowerbed[0] == 0 and n <= 1

        # First plot
        if flowerbed[0] == 0 and flowerbed[1] == 0:
            flowerbed[0] = 1
            count += 1

        # Last plot
        if flowerbed[ni] == 0 and flowerbed[ni - 1] == 0:
            flowerbed[ni] = 1
            count += 1

        # Middle plots
        for i in range(1, ni):
            if flowerbed[i] == 0 and flowerbed[i - 1] == 0 and flowerbed[i + 1] == 0:
                flowerbed[i] = 1
                count += 1

        return count >= n

