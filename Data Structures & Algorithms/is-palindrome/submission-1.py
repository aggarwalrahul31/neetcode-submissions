class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = s.lower()
        s1 = ''.join(x for x in s1 if x.isalnum())
        return s1 == s1[::-1]
        