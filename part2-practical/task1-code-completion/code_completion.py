Task 1: AI-Powered Code Completion
Python function to sort a list of dictionaries by a specific key
"""

# AI-Suggested Implementation (GitHub Copilot)
def sort_list_of_dicts_ai(data, key):
    """
    Sort a list of dictionaries by a specific key using AI-suggested approach
    """
    return sorted(data, key=lambda x: x[key])

# Manual Implementation
def sort_list_of_dicts_manual(data, key):
    """
    Manual implementation to sort a list of dictionaries by key
    """
    # Create a list of tuples (key_value, original_dict)
    temp_list = [(item[key], item) for item in data]
    
    # Sort the list of tuples by the key value
    temp_list.sort(key=lambda x: x[0])
    
    # Extract the sorted dictionaries
    sorted_data = [item[1] for item in temp_list]
    
    return sorted_data

# Test both implementations
if __name__ == "__main__":
    # Sample data
    sample_data = [
        {'name': 'John', 'age': 25},
        {'name': 'Alice', 'age': 30},
        {'name': 'Bob', 'age': 22}
    ]
    
    print("Original data:", sample_data)
    print("AI-sorted by age:", sort_list_of_dicts_ai(sample_data, 'age'))
    print("Manual-sorted by age:", sort_list_of_dicts_manual(sample_data, 'age'))
    
    # Performance comparison
    import time
    
    # Larger dataset for performance testing
    large_data = [{'id': i, 'value': 1000-i} for i in range(1000)]
    
    # Test AI version
    start_time = time.time()
    for _ in range(1000):
        sort_list_of_dicts_ai(large_data, 'value')
    ai_time = time.time() - start_time
    
    # Test manual version
    start_time = time.time()
    for _ in range(1000):
        sort_list_of_dicts_manual(large_data, 'value')
    manual_time = time.time() - start_time
    
    print(f"\nPerformance Comparison (1000 iterations):")
    print(f"AI Version: {ai_time:.4f} seconds")
    print(f"Manual Version: {manual_time:.4f} seconds")