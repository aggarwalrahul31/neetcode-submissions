class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        self.s = s
        self.t = t
        s= sorted(s)
        t = sorted(t)
        return s ==t
        