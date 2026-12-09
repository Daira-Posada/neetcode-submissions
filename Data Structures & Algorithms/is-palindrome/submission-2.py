class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = re.sub(r"[^A-Za-z0-9]", "", s).lower()
        print(s)
        print(s[::-1])
        return s[::-1] == s
        