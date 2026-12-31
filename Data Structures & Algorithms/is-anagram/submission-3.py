class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        s_count = defaultdict(int)
        t_count = defaultdict(int)

        for i in range(len(s)):
            if s[i] in s_count:
                s_count[s[i]] += 1
            s_count[s[i]] = 1
        for j in range(len(t)):
            if t[j] in t_count:
                t_count[t[j]] += 1
            t_count[t[j]] = 1
        return s_count == t_count