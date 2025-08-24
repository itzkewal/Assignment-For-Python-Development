#Method 1
num = int(input("Enter a number: "))
n1, n2 = 0, 1
sum = 0
while sum < num:
    print(sum, end=' ')
    n1 = n2
    n2 = sum
    sum = n1 + n2

# Output: 0 1 1 2 3 5 8 13 21 34

#Method 2
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        fib_sequence = [0, 1]
        for i in range(2, n):
            next_value = fib_sequence[-1] + fib_sequence[-2]
            fib_sequence.append(next_value)
        return fib_sequence