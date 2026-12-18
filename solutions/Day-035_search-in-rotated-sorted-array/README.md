# Day 35: Search in Rotated Sorted Array

- **Problem Link:** [LeetCode #33 - Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)
- **Difficulty:** 🟡 Medium
- **Topic:** Binary Search
- **Date Solved:** 2026-12-18

---

## 📝 Problem Statement

There is an integer array `nums` sorted in ascending order (with **distinct** values).

Prior to being passed to your function, `nums` is **possibly rotated** at an unknown pivot index `k` (`1 <= k < nums.length`) such that the resulting array is `[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]`.

Given the array `nums` after the possible rotation and an integer `target`, return the index of `target` if it is in `nums`, or `-1` if it is not in `nums`.

You must write an algorithm with **$O(\log n)$ runtime complexity**.

### Example 1:
```text
Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
```

### Example 2:
```text
Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1
```

### Example 3:
```text
Input: nums = [1], target = 0
Output: -1
```

### Constraints:
- `1 <= nums.length <= 5000`
- `-10^4 <= nums[i] <= 10^4`
- All values of `nums` are **unique**.
- `nums` is an ascending array that is possibly rotated.
- `-10^4 <= target <= 10^4`

---

## 💡 Algorithmic Approaches

### 1. Linear Scan (Brute Force)
- Scan the entire array until `target` is found.
- **Time Complexity:** $O(N)$ — Violates the $O(\log N)$ requirement.
- **Space Complexity:** $O(1)$.

### 2. Two-Pass Binary Search (Find Pivot + Search)
- First, find the pivot (minimum element index) using the Day 34 algorithm in $O(\log N)$.
- Then run standard binary search on whichever sorted segment (`[0, pivot-1]` or `[pivot, n-1]`) contains `target`.
- **Time Complexity:** $O(\log N)$.
- **Space Complexity:** $O(1)$.

### 3. Single-Pass Binary Search (Optimal) 🚀
- **Key Insight:** When dividing `[left, right]` at `mid`, **at least one half** (`[left, mid]` or `[mid, right]`) is guaranteed to be strictly sorted.
- **Decision Logic:**
  1. Check if `nums[mid] == target`; if so, return `mid`.
  2. If `nums[left] <= nums[mid]`, the **left half** is sorted:
     - If `nums[left] <= target < nums[mid]`, target must be in the left half $\rightarrow$ `right = mid - 1`.
     - Otherwise, target is in the right half $\rightarrow$ `left = mid + 1`.
  3. Else, the **right half** is sorted:
     - If `nums[mid] < target <= nums[right]`, target must be in the right half $\rightarrow$ `left = mid + 1`.
     - Otherwise, target is in the left half $\rightarrow$ `right = mid - 1`.

### Complexity:
- **Time Complexity:** $O(\log N)$ — Eliminates half of the search interval in every iteration in a single pass.
- **Space Complexity:** $O(1)$ — Uses only constant pointer variables.

---

## 💻 Python Implementation

```python
from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1
```

---

## 🔑 Single-Pass Binary Search Trace

```
nums = [4, 5, 6, 7, 0, 1, 2], target = 0
Index:  0  1  2  3  4  5  6

Step 1: left = 0 (4), right = 6 (2), mid = 3 (7)
        nums[0] <= nums[3] (4 <= 7) -> left half [4, 5, 6, 7] is sorted
        Is 4 <= 0 < 7? False -> search right -> left = 4

Step 2: left = 4 (0), right = 6 (2), mid = 5 (1)
        nums[4] <= nums[5] (0 <= 1) -> left half [0, 1] is sorted
        Is 0 <= 0 < 1? True -> search left -> right = 4

Step 3: left = 4 (0), right = 4 (0), mid = 4 (0)
        nums[4] == 0 -> FOUND! Return 4 ✓
```

---

## 🧪 Verification & Test Cases

The solution includes 11 automated unit tests:
1. Standard rotated array, target in right portion (`[4, 5, 6, 7, 0, 1, 2]`, `0` → `4`)
2. Standard rotated array, target absent (`[4, 5, 6, 7, 0, 1, 2]`, `3` → `-1`)
3. Single element absent (`[1]`, `0` → `-1`)
4. Single element present (`[1]`, `1` → `0`)
5. Two elements rotated, target at start (`[3, 1]`, `3` → `0`)
6. Two elements rotated, target at end (`[3, 1]`, `1` → `1`)
7. Unrotated sorted array (`[1, 2, 3, 4, 5, 6]`, `5` → `4`)
8. Target in left sorted portion (`[6, 7, 8, 1, 2, 3, 4]`, `7` → `1`)
9. Target exactly at pivot minimum (`[5, 6, 7, 1, 2, 3, 4]`, `1` → `3`)
10. Rotated array with negative integers (`[2, 5, -4, -2, 0, 1]`, `-2` → `3`)
11. Empty array boundary (`[]`, `5` → `-1`)
