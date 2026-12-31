class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        l = 0
        max_length = 1

        for r in range(1, len(s)):
            while s[r] in charSet:
                l += 1
                charSet.remove(s[r])
            charSet.add(s[r])
            max_length = max((r - l), max_length)

        return max_length
            
            

