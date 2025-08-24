# Method 1 Srting 
'''
def is_plindrome(s):
    s = s.lower()
    return s == s[::-1]

# Example usage
print(is_plindrome("Madam"))  # True
'''

# Method 2 Number

i = int(input("Enter a number: "))
rev = 0
original = i

while i > 0:
    rev = (rev * 10) + i % 10
    i //= 10
if original == rev:
    print("The number is a palindrome")
else:
    print("The number is not a palindrome")
