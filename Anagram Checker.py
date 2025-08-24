# Method 1
def is_Anagram(str1, str2):
    str1 = str1.lower()
    str2 = str2.lower()
    return sorted(str1) == sorted(str2)
# Example usage
str1 = "Listen"
str2 = "Silent"

if is_Anagram(str1, str2):
    print(f'"{str1}" and "{str2}" are anagrams.')
else:
    print(f'"{str1}" and "{str2}" are not anagrams.')

# Output: "Listen" and "Silent" are anagrams.

# Method 2

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

str1 = str1.lower()
str2 = str2.lower()

if len(str1) == len(str2):
    sorted_str1 = sorted(str1)
    sorted_str2 = sorted(str2)
    if sorted_str1 == sorted_str2:
        print(f'"{str1}" and "{str2}" are anagrams.')
    else:
        print(f'"{str1}" and "{str2}" are not anagrams.')
else:
    print(f'"{str1}" and "{str2}" are not anagrams.') 

# Output: "Race" and "Care" are anagrams.