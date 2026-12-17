class Solution:
    def isValid(self, s):
        # Match each closer with the most recent unmatched opener.
        stack = []
        pairs = {')':'(', ']':'[', '}':'{'}
        for c in s:
            if c in pairs:
                if not stack or stack.pop() != pairs[c]:
                    return False
            else:
                stack.append(c)
        return not stack

if __name__ == "__main__":
    assert Solution().isValid("([])") == True
    assert Solution().isValid("([)]") == False
    assert Solution().isValid(")") == False

