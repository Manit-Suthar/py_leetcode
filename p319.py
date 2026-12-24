from math import isqrt

class Solution:
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)
        #return int(n ** 0.5)

print(Solution().bulbSwitch(3))