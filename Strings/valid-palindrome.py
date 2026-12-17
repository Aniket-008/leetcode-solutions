class Solution:
    def isPalindrome(self, s):
        # Filter punctuation and compare lowercase characters in both directions.
        clean = [c.lower() for c in s if c.isalnum()]
        return clean == clean[::-1]

if __name__ == "__main__":
    assert Solution().isPalindrome("A,a") == True
    assert Solution().isPalindrome("ab") == False
    assert Solution().isPalindrome("!") == True

