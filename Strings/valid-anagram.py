class Solution:
    def isAnagram(self, s, t):
        # Compare frequencies for the fixed lowercase alphabet.
        from collections import Counter
        return Counter(s) == Counter(t)

if __name__ == "__main__":
    assert Solution().isAnagram("tea","eat") == True
    assert Solution().isAnagram("a","aa") == False

