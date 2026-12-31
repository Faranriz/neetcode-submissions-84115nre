class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""

        res = ""
        for s in strs:
            res += str(s)
            res += "#"

        return res

    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        return s.split("#")[:-1]