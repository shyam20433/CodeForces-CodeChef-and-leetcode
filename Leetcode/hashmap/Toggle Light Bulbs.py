class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count=Counter(bulbs)
        return [i for i in sorted(count) if count[i]%2]