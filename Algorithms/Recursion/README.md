### Nested Dictionary Search with Path Tracking

#### **Problem Description**
You are tasked with creating a function that searches for a specific key in a deeply nested dictionary and returns the value of that key along with the path to reach it. The path should be represented as a list of keys.

#### **Function Signature**
```python
def find_key_path(nested_dict: dict, search_key: str) -> tuple:
    """
    Recursively searches for a key in a nested dictionary and returns its value and the path to it.

    Args:
        nested_dict (dict): The nested dictionary to search in.
        search_key (str): The key to search for.

    Returns:
        tuple: A tuple (value, path) where value is the value associated with the key,
               and path is a list of keys showing how to reach it. If the key is not found,
               return (None, []).
    """
```

---

#### **Requirements**
1. The function should use recursion to navigate the nested dictionary.
2. It should handle dictionaries containing dictionaries, lists, and other data types.
3. If the key is found:
   - Return the value associated with the key.
   - Return the path to the key as a list of keys in the order they were traversed.
4. If the key is not found, return `(None, [])`.
5. Assume no two keys in the nested dictionary will conflict on the same path.
6. The function should handle large and deeply nested dictionaries efficiently.

---

#### **Example Usage**
```python
# Example 1
nested_dict = {
    "a": {
        "b": {
            "c": 42,
            "d": "hello"
        },
        "e": "world"
    },
    "f": {
        "g": {
            "h": {
                "i": 99
            }
        }
    }
}

result = find_key_path(nested_dict, "i")
print(result)  # Output: (99, ['f', 'g', 'h', 'i'])

# Example 2
result = find_key_path(nested_dict, "z")
print(result)  # Output: (None, [])
```

---

#### **Hints**
1. **Recursive Breakdown:** Think of a nested dictionary as a tree. At each level, recursively search each branch for the desired key.
2. **Tracking Path:** Use a helper function that keeps track of the current path as you go deeper into the dictionary.
3. **Base Case:** If the current level contains the key, return its value and the current path.
4. **Iterating Lists:** If a value is a list, iterate through the list and search its elements recursively.
5. **Key Absence:** If the key is not found in any branch, backtrack to the previous level.

---