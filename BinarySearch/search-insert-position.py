class Solution:
    def searchInsert(self, nums, target):
        # Halve the sorted interval until lo is the first possible target position. Return that insertion index.
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo+hi)//2
            if nums[mid] < target:
                lo = mid+1
            else:
                hi = mid
        return lo

if __name__ == "__main__":
    assert Solution().searchInsert([1,3,5],3) == 1
    assert Solution().searchInsert([1],2) == 1

