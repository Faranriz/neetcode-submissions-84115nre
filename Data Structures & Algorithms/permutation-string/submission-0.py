from collections import Counter, defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        l = 0
        s1_freq = Counter(s1)
        for r in range(len(s1), len(s2) - 1):
            if Counter(s2[l : r]) == s1_freq:
                return True
            else:
                l += 1
            
        return False