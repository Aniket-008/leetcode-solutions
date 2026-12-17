# Search Insert Position

## Approach
Halve the sorted interval until lo is the first possible target position. Return that insertion index.

## Complexity
Time and auxiliary space respectively: O(log n) / O(1).

## Notes
Boundary check: searchInsert([1],2) should return 1. Run python3 BinarySearch/search-insert-position.py from the repository root.
