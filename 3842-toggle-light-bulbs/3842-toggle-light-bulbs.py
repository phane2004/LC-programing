class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = Counter(bulbs)
        res = []
        for i, j in freq.items():
            if j % 2 == 1:
                res.append(i)
        res.sort()
        return res

