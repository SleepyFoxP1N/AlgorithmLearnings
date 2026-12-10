### Advanced Problem: Counting Important Reverse Pairs

#### **Problem Statement**

Given an array of integers `nums`, an **important reverse pair** is defined as a pair of indices `(i, j)` such that:

- \( i < j \)
- \( nums[i] > 2 \times nums[j] \)

Your task is to write an algorithm that counts the total number of important reverse pairs in the array. To achieve the required efficiency, you must implement a modified merge sort algorithm with a time complexity of \(O(n \log n)\).

#### **Requirements**

- **Function Signature:**  
  Implement a function named `countReversePairs(nums: List[int]) -> int`.

- **Input:**  
  An array of integers `nums`.

- **Output:**  
  An integer representing the total count of important reverse pairs.

- **Algorithmic Constraints:**  
  - Use a divide and conquer approach (i.e., merge sort) to sort the array.
  - While merging two sorted halves, count the number of important reverse pairs.
  - The solution must run in \(O(n \log n)\) time complexity.

- **Memory Constraints:**  
  - Aim to use additional space efficiently. (A standard merge sort typically requires \(O(n)\) extra space.)

#### **Example Usage**

```python
def countReversePairs(nums):
    # Your implementation using modified merge sort goes here
    pass

# Example usage:
input_array = [1, 3, 2, 3, 1]
result = countReversePairs(input_array)
print("Number of important reverse pairs:", result)  # Expected output: 2
```

**Explanation:**  
For the input `[1, 3, 2, 3, 1]`, the important reverse pairs are:
- The pair `(3, 1)` where the first `3` (at index 1) is paired with the last `1` (at index 4).
- The pair `(3, 1)` where the second `3` (at index 3) is paired with the last `1` (at index 4).

Thus, the output is `2`.

#### **Hints**

- **Divide and Conquer:**  
  Start by splitting the array into two halves recursively until each subarray has at most one element.

- **Counting While Merging:**  
  - Before merging two sorted subarrays, use two pointers (one for each half) to count how many elements in the right subarray satisfy the condition \( nums[i] > 2 \times nums[j] \) for each element in the left subarray.
  - Increment your count accordingly during the merge step.

- **Merge Process:**  
  After counting, proceed with the normal merge step to combine the two sorted subarrays into a single sorted array.

- **Edge Cases:**  
  Consider arrays with duplicate elements or negative numbers, as they can affect the condition \( nums[i] > 2 \times nums[j] \).

---