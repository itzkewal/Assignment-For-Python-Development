'''
#Method 1
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
    
# Example usage
print(factorial(5))  # Output: 120

'''
#Method 2
num = int(input("Enter a number: "))
fact = 1

while num > 1:
    fact = fact * num
    num -= 1
print("Factorial is:", fact)

# Method 3 Recursive
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)