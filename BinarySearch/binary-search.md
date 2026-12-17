# Binary Search

## Approach
Halve the sorted interval until lo is the first possible target position. Check equality.

## Complexity
Time and auxiliary space respectively: O(log n) / O(1).

## Notes
Boundary check: search([1],2) should return -1. Run python3 BinarySearch/binary-search.py from the repository root.
