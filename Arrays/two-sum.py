class Solution:
    def twoSum(self, nums, target):
        # Look up the complement before storing the index to avoid reusing it.
        seen = {}
        for i, x in enumerate(nums):
            if target-x in seen:
                return [seen[target-x], i]
            seen[x] = i

if __name__ == "__main__":
    assert Solution().twoSum([2,7,11],9) == [0, 1]
    assert Solution().twoSum([3,3],6) == [0, 1]

