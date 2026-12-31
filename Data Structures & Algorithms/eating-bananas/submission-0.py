import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if len(piles) == h:
            return max(piles)

        l, r = 1, max(piles)
        while l < r:
            count = 0
            k = (l + r) // 2
            for p in piles:
                count += math.ceil(p // k)
            if count == h:
                return k
            elif count < h:
                r = k - 1
            else:
                l = k + 1
        return k