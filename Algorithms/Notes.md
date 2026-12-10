### **Time and Space Complexity in Algorithms**
Time and space complexity are fundamental concepts in computer science that measure how efficiently an algorithm runs and how much memory it uses.

---

## **1. Time Complexity**
Time complexity refers to the amount of time an algorithm takes to run as a function of the input size \( n \). It describes the relationship between input size and the number of operations an algorithm performs.

### **Big-O Notation**
Time complexity is typically expressed using **Big-O notation (O)**, which provides an upper bound on the algorithm’s growth rate. Some common complexities are:

| **Notation** | **Complexity Name**  | **Example Algorithm** |
|-------------|---------------------|------------------------|
| \( O(1) \) | Constant Time | Accessing an element in an array |
| \( O(\log n) \) | Logarithmic Time | Binary search |
| \( O(n) \) | Linear Time | Iterating through an array |
| \( O(n \log n) \) | Linearithmic Time | Merge Sort, Quick Sort (average case) |
| \( O(n^2) \) | Quadratic Time | Bubble Sort, Selection Sort |
| \( O(n^3) \) | Cubic Time | Floyd-Warshall algorithm |
| \( O(2^n) \) | Exponential Time | Recursive Fibonacci |
| \( O(n!) \) | Factorial Time | Traveling Salesman (brute force) |

### **Example: Time Complexity Analysis**
#### **Example 1: Iterating through an array**
```lua
function printArray(arr)
    for i = 1, #arr do
        print(arr[i])
    end
end
```
- The loop runs \( n \) times.
- **Time Complexity:** \( O(n) \) (Linear)

#### **Example 2: Nested loops**
```lua
function printPairs(arr)
    for i = 1, #arr do
        for j = 1, #arr do
            print(arr[i], arr[j])
        end
    end
end
```
- The inner loop runs \( n \) times for each iteration of the outer loop.
- **Total operations:** \( n \times n = n^2 \)
- **Time Complexity:** \( O(n^2) \) (Quadratic)

---

## **2. Space Complexity**
Space complexity measures the amount of memory an algorithm needs as a function of the input size \( n \). It includes:
1. **Auxiliary space** - Extra memory used by the algorithm (e.g., recursion stack, temporary arrays).
2. **Input storage** - Memory required to store the input.

### **Common Space Complexities**
| **Notation** | **Complexity Name** | **Example Algorithm** |
|-------------|---------------------|-----------------------|
| \( O(1) \) | Constant Space | Swapping two variables |
| \( O(n) \) | Linear Space | Storing an array |
| \( O(n^2) \) | Quadratic Space | Storing a 2D matrix |

### **Example: Space Complexity Analysis**
#### **Example 1: Using constant space**
```lua
function sumArray(arr)
    local sum = 0  -- Only one variable used
    for i = 1, #arr do
        sum = sum + arr[i]
    end
    return sum
end
```
- **Space Complexity:** \( O(1) \) (Constant) since it uses a single variable.

#### **Example 2: Using additional space (recursion)**
```lua
function factorial(n)
    if n == 0 then
        return 1
    end
    return n * factorial(n - 1)
end
```
- The recursive calls take up memory in the call stack.
- **Space Complexity:** \( O(n) \) (Linear) due to recursive function calls.

---

## **3. Trade-Off Between Time and Space Complexity**
- Some algorithms use **less time but more space** (e.g., **memoization in dynamic programming**).
- Others use **less space but more time** (e.g., **recursive vs. iterative Fibonacci**).

#### **Example: Fibonacci Trade-off**
- **Recursive Fibonacci (high time, low space)**
  - \( O(2^n) \) time complexity, \( O(n) \) space complexity (due to recursion).
- **Dynamic Programming Fibonacci (low time, high space)**
  - \( O(n) \) time complexity, \( O(n) \) space complexity.

---

## **Conclusion**
- **Time complexity** determines how fast an algorithm runs.
- **Space complexity** determines how much memory it uses.
- **Big-O notation** helps classify algorithms efficiently.
- **Optimization** often involves a trade-off between time and space.
