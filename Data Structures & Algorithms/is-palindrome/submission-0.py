class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = ''.join(re.findall(r'\b[a-z0-9]+\b', s))
        return s == s[::-1]
        