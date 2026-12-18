"""
LeetCode #33: Search in Rotated Sorted Array
Difficulty: Medium
Topic: Binary Search
Date Solved: 2026-12-18

Problem:
There is an integer array `nums` sorted in ascending order (with distinct values).

Prior to being passed to your function, `nums` is possibly rotated at an unknown
pivot index `k` (1 <= k < nums.length) such that the resulting array is
[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed).

Given the array `nums` after the possible rotation and an integer `target`,
return the index of `target` if it is in `nums`, or -1 if it is not in `nums`.

You must write an algorithm with O(log n) runtime complexity.
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        Search for target in a rotated sorted array using Single-Pass Binary Search.

        Intuition:
        Even though the array is rotated at some pivot, when we split the search
        interval [left, right] at `mid`, AT LEAST ONE of the two halves
        ([left, mid] or [mid, right]) is guaranteed to be strictly sorted.

        We can determine which half is sorted by comparing `nums[left]` and `nums[mid]`:
        1. If `nums[left] <= nums[mid]`, the left half [left, mid] is sorted:
           - Check if `target` lies within the sorted range `[nums[left], nums[mid])`:
             - Yes -> discard right half (`right = mid - 1`).
             - No  -> target must be in the right half (`left = mid + 1`).
        2. Otherwise, the right half [mid, right] must be sorted:
           - Check if `target` lies within the sorted range `(nums[mid], nums[right]]`:
             - Yes -> discard left half (`left = mid + 1`).
             - No  -> target must be in the left half (`right = mid - 1`).

        Complexity:
        - Time Complexity: O(log N) — Search space is halved on each iteration.
        - Space Complexity: O(1) — Only constant pointer variables used.
        """
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid

            # Left half [left..mid] is sorted
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            # Right half [mid..right] is sorted
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


# --- Unit Tests ---
def test_search():
    solver = Solution()

    # Test Case 1: LeetCode Example 1 (target in right rotated portion)
    assert solver.search([4, 5, 6, 7, 0, 1, 2], 0) == 4, "TC1 failed"

    # Test Case 2: LeetCode Example 2 (target absent)
    assert solver.search([4, 5, 6, 7, 0, 1, 2], 3) == -1, "TC2 failed"

    # Test Case 3: LeetCode Example 3 (single element, absent)
    assert solver.search([1], 0) == -1, "TC3 failed"

    # Test Case 4: Single element (present)
    assert solver.search([1], 1) == 0, "TC4 failed"

    # Test Case 5: Two elements rotated, target at index 0
    assert solver.search([3, 1], 3) == 0, "TC5 failed"

    # Test Case 6: Two elements rotated, target at index 1
    assert solver.search([3, 1], 1) == 1, "TC6 failed"

    # Test Case 7: Fully sorted (no rotation / rotated n times)
    assert solver.search([1, 2, 3, 4, 5, 6], 5) == 4, "TC7 failed"

    # Test Case 8: Target in left sorted portion
    assert solver.search([6, 7, 8, 1, 2, 3, 4], 7) == 1, "TC8 failed"

    # Test Case 9: Target at pivot (minimum element)
    assert solver.search([5, 6, 7, 1, 2, 3, 4], 1) == 3, "TC9 failed"

    # Test Case 10: Negative numbers in rotated array
    assert solver.search([2, 5, -4, -2, 0, 1], -2) == 3, "TC10 failed"

    # Test Case 11: Empty array edge case
    assert solver.search([], 5) == -1, "TC11 failed"

    print("All unit tests passed successfully!")


if __name__ == "__main__":
    test_search()
