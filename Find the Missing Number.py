def find_missing_number(arr, n):
    total = n * (n + 1) // 2
    sum_of_arr = sum(arr)
    return total - sum_of_arr
# Example usage
arr = [1, 2, 4, 5, 6]
n = 6
missing_number = find_missing_number(arr, n)
print(f"The missing number is: {missing_number}")  # Output: The missing number is: 3
