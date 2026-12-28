# Python Installation and Setup
# 1. Visit the official Python website: https://www.python.org/downloads/
# 2. Download the latest stable version of Python for Windows.
# 3. Open the installer and select Add Python to PATH if available.
# 4. Click Install Now and complete the installation.
# 5. Open Command Prompt and run python --version to verify the installation.
# 6. Run pip --version to check whether pip is installed.
# 7. Download and install Visual Studio Code from https://code.visualstudio.com/
# 8. Open VS Code and install the Python extension by Microsoft.
# 9. Select the Python interpreter using Ctrl + Shift + P → Python: Select Interpreter.
# 10. Create a Python file named hello.py.
# 11. Write a basic program: print("Hello, World!").
# 12. Open the terminal and run python hello.py.
# 13. Verify the output to confirm that Python is working properly.

# 1. Check whether a number is even or odd

"""num = int(input("Enter The Number:"))

if num % 2== 0:
    print("Even")
else:
    print("Odd")"""    

# 2. Find the largest of three numbers    
"""a,b,c = 10,20,30;

if a>=b and a>=c:
    print("a is Greater")
elif b>=a and b>=c:
    print("b is Greater")
else:
    print("C is Greater")"""        

# 3. Check whether a number is prime

"""n= int(input("Enter The Number:"))

if n<2:
    print("Not Prime")
else:
    for i in range (2,n):
        if n % i == 0:
            print("Number Is Not Prime")
            break
    else:
            print("Number is Prime")"""   

        
# 4. Find the factorial of a number

"""num = int(input("Enter The Number:"))

fact = 1

for i in range(1,num+1):
    fact= fact * i
print(fact)"""

# 5. Fibonacci series

"""a,b = 0,1
for i in range(10):
    print(a, end=" ")
    a, b = b,a + b"""

# 6. Check Armstrong number

"""n = 153
total = 0

for i in str(n):
    total += int(i) ** len(str(n))

if total == n:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")"""

#7. Reverse a number
"""n = 1234
rev = 0

while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

print(rev)"""

#8. Find the sum of digits
"""n = 1234
total = 0

while n > 0:
    total += n % 10
    n = n // 10

print(total)"""

#9. Swap two numbers without a third variable

"""a=10;
b=30;

swap = a,b=b,a;
print(a,b)"""

# 10. Reverse a String

"""s = "Walstar"
print(s[::-1])
"""
# 11. Reverse a String Without Slicing
'''s = "Python"
rev = ""

for i in s:
    rev = i + rev

print(rev)'''

# 12. Check Palindrome String
"""s = "madam"

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
"""
# 13. Count Vowels in a String
"""s="Hello Manish"
count=0

for i in s.lower():
    if i in "aeiou":
        count += 1

print(count)"""
# 14. Count the Frequency of Characters
"""s = "hello"
freq = {}

for i in s:
    freq[i] = freq.get(i, 0) + 1

print(freq)"""
# 15. Check Whether Two Strings Are Anagrams
# Two strings are called anagrams if they contain the same characters with the same frequency but in a different or identical order.

# Examples: listen – silent, earth – heart, race – care.
"""s1= "silent"
s2= "listen"

if sorted(s1)==sorted(s2):

    print("Anagram")
else:
    print("Not Anagram")"""

# 16. Remove Duplicate Characters from a String    
"""s = "Programming"
result = " "
for i in s:
    if i not in result:
        result +=i
print(result)"""

# Alternative method using a built-in function
"""s = "programming"

result = "".join(dict.fromkeys(s))

print(result)"""

# 17. Count Words in a String
"""s = "Python is easy to learn"

print(len(s.split()))"""

# Basic Python Programming
# After successfully installing Python and setting up VS Code, I practiced basic Python programs to understand the following concepts:
# - Variables and data types
# - Arithmetic and logical operators
# - Conditional statements (if, elif, else)
# - Loops (for and while)
# - String operations and manipulation
# - Lists, tuples, sets and dictionaries
# - Functions and recursion
# - Basic problem-solving techniques