class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ""
        for c in s:
            if c.isalnum():
                new_s += c.lower()
        for c in range(int(len(new_s)/2)):
            if new_s[c] != new_s[len(new_s) - 1 - c]:
                return False
            
        return True