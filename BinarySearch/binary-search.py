class Solution:
    def search(self, nums, target):
        # Halve the sorted interval until lo is the first possible target position. Check equality.
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo+hi)//2
            if nums[mid] < target:
                lo = mid+1
            else:
                hi = mid
        return lo if lo < len(nums) and nums[lo] == target else -1

if __name__ == "__main__":
    assert Solution().search([1,3,5],3) == 1
    assert Solution().search([1],2) == -1

