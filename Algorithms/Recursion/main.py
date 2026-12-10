def find_key_path(nested_dict: dict, search_key: str) -> tuple:
    def helper(current, path):
        if isinstance(current, dict):
            for key, value in current.items():
                new_path = path + [key]
                if key == search_key:
                    return value, new_path
                result = helper(value, new_path)
                if result is not None:
                    return result
        elif isinstance(current, list):
            for index, item in enumerate(current):
                result = helper(item, path + [f"[{index}]"])
                if result is not None:
                    return result
        return None

    result = helper(nested_dict, [])
    return result if result else (None, [])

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

print(find_key_path(nested_dict, "i")) 
print(find_key_path(nested_dict, "z"))  

nested_dict_with_list = {
    "x": [
        {"y": {"z": "found"}},
        {"a": {"b": 10}}
    ]
}

print(find_key_path(nested_dict_with_list, "z"))  
