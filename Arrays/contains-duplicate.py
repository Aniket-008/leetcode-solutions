class Solution:
    def containsDuplicate(self, nums):
        # A set loses repeated entries. Compare its size with the input length.
        return len(set(nums)) != len(nums)

if __name__ == "__main__":
    assert Solution().containsDuplicate([1,2,1]) == True
    assert Solution().containsDuplicate([1]) == False

