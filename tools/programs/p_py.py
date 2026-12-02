# Python – 50 programs, basic → advanced.  (level, title, description, code, stdin)
B, I, A = 1, 2, 3
P = [
(B, "Hello World and print()", "Print text, numbers and many values.", '''print("Hello, World!")
print("Welcome to COPA Python")
print(10 + 20)
print("Name:", "Amit", "Age:", 18)
print("A", "B", "C", sep="-")
print("No new line", end=" ... ")
print("continued")''', ""),
(B, "Variables and Data Types", "int, float, str, bool and type().", '''name = "Neha"
age = 19
height = 5.4
is_student = True

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))''', ""),
(B, "Arithmetic Operators", "+ - * / // % ** in Python.", '''a, b = 17, 5
print("a + b  =", a + b)
print("a - b  =", a - b)
print("a * b  =", a * b)
print("a / b  =", a / b)
print("a // b =", a // b)   # floor division
print("a % b  =", a % b)    # remainder
print("a ** 2 =", a ** 2)   # power''', ""),
(B, "Input – Add Two Numbers", "Read numbers from the user with input().", '''a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)''', "25\n17\n"),
(B, "Area of Rectangle", "Area and perimeter from length and width.", '''length = float(input("Length: "))
width = float(input("Width: "))
print("Area      =", length * width)
print("Perimeter =", 2 * (length + width))''', "12\n7.5\n"),
(B, "Simple Interest", "SI = P × R × T / 100", '''p = float(input("Principal: "))
r = float(input("Rate (%): "))
t = float(input("Time (years): "))
si = p * r * t / 100
print("Simple Interest =", si)
print("Total Amount    =", p + si)''', "10000\n8\n3\n"),
(B, "Celsius to Fahrenheit", "F = C × 9/5 + 32", '''c = float(input("Temperature in Celsius: "))
f = c * 9 / 5 + 32
print(c, "°C =", f, "°F")''', "37\n"),
(B, "Swap Two Numbers", "Swap with a temporary variable and the Python way.", '''a, b = 10, 20
print("Before:", a, b)
temp = a
a = b
b = temp
print("After (temp):", a, b)
a, b = b, a
print("After (Python way):", a, b)''', ""),
(B, "Even or Odd", "Use the % operator with if-else.", '''n = int(input("Enter a number: "))
if n % 2 == 0:
    print(n, "is Even")
else:
    print(n, "is Odd")''', "27\n"),
(B, "Largest of Three Numbers", "if-elif-else and max().", '''a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c
print("Largest =", largest)
print("Using max():", max(a, b, c))''', "45\n92\n38\n"),
(B, "Grade from Marks", "if-elif ladder.", '''marks = int(input("Enter marks (0-100): "))
if marks >= 75:
    grade = "A – Distinction"
elif marks >= 60:
    grade = "B – First Class"
elif marks >= 50:
    grade = "C – Second Class"
elif marks >= 40:
    grade = "D – Pass"
else:
    grade = "F – Fail"
print("Grade:", grade)''', "68\n"),
(B, "Leap Year", "Check if a year is a leap year.", '''year = int(input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")''', "2028\n"),
(B, "Multiplication Table (for loop)", "Print the table of a number.", '''n = int(input("Table of: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)''', "7\n"),
(B, "Sum of N Natural Numbers (while)", "1 + 2 + … + n using a while loop.", '''n = int(input("Enter n: "))
total = 0
i = 1
while i <= n:
    total += i
    i += 1
print("Sum of first", n, "numbers =", total)
print("Formula n(n+1)/2 =", n * (n + 1) // 2)''', "100\n"),
(B, "Factorial", "n! using a loop.", '''n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print(n, "! =", fact, sep="")''', "6\n"),
(B, "Fibonacci Series", "Print the first n terms.", '''n = int(input("How many terms? "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()''', "12\n"),
(B, "Prime Number Check", "A prime has exactly two factors.", '''n = int(input("Enter a number: "))
is_prime = n > 1
for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
        is_prime = False
        break
print(n, "is Prime" if is_prime else "is not Prime")''', "97\n"),
(B, "Reverse a Number", "Reverse the digits using // and %.", '''n = int(input("Enter a number: "))
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print("Reversed =", rev)''', "12345\n"),
(B, "Palindrome String", "Reads the same forwards and backwards.", '''word = input("Enter a word: ")
if word.lower() == word.lower()[::-1]:
    print(word, "is a Palindrome")
else:
    print(word, "is not a Palindrome")''', "Madam\n"),
(B, "Sum of Digits", "Add all digits of a number.", '''n = input("Enter a number: ")
total = 0
for d in n:
    total += int(d)
print("Sum of digits =", total)''', "45872\n"),
(I, "String Methods", "upper, lower, title, replace, split, find, count.", '''s = "computer operator and programming assistant"
print(s.upper())
print(s.title())
print(s.replace("operator", "OPERATOR"))
print(s.split())
print("Length:", len(s))
print("Find 'and':", s.find("and"))
print("Count 'o':", s.count("o"))
print(s[0:8], "|", s[-9:])''', ""),
(I, "Count Vowels and Consonants", "Loop through each letter.", '''text = input("Enter a sentence: ")
vowels = consonants = 0
for ch in text.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
print("Vowels    :", vowels)
print("Consonants:", consonants)''', "Industrial Training Institute\n"),
(I, "List Operations", "append, insert, remove, sort, slicing.", '''marks = [78, 92, 65, 88]
marks.append(71)
marks.insert(0, 99)
print(marks)
marks.remove(65)
marks.sort()
print("Sorted :", marks)
print("Reverse:", marks[::-1])
print("Max:", max(marks), "Min:", min(marks), "Sum:", sum(marks))
print("First two:", marks[:2])''', ""),
(I, "List Comprehension", "Create lists in one line.", '''squares = [n * n for n in range(1, 11)]
evens = [n for n in range(1, 21) if n % 2 == 0]
names = ["amit", "neha", "ravi"]
caps = [n.capitalize() for n in names]
print(squares)
print(evens)
print(caps)''', ""),
(I, "Tuples", "Ordered, unchangeable collections.", '''student = ("Pooja", 21, "COPA")
print(student)
print("Name :", student[0])
name, age, trade = student          # unpacking
print(name, "-", trade)
print("Length:", len(student))
print("Index of 'COPA':", student.index("COPA"))
months = ("Jan", "Feb", "Mar") * 2
print(months)''', ""),
(I, "Set Operations", "Union, intersection, difference.", '''copa = {"Amit", "Neha", "Ravi", "Kiran"}
python_club = {"Neha", "Kiran", "Sagar"}
print("Union       :", sorted(copa | python_club))
print("Intersection:", sorted(copa & python_club))
print("Only COPA   :", sorted(copa - python_club))
copa.add("Pooja")
print("After add   :", sorted(copa))''', ""),
(I, "Dictionary – Student Marks", "key: value pairs, loop and update.", '''marks = {"Theory": 78, "Practical": 92, "Employability": 85}
marks["Workshop"] = 70               # add
marks["Theory"] = 80                 # update
for subject, m in marks.items():
    print(f"{subject:<14}: {m}")
print("Total:", sum(marks.values()))
print("Best subject:", max(marks, key=marks.get))''', ""),
(I, "Functions with Default Arguments", "Parameters with default values and keyword arguments.", '''def greet(name, msg="Good morning"):
    print(msg + ",", name + "!")

def power(base, exp=2):
    return base ** exp

greet("Amit")
greet("Neha", "Good evening")
print(power(5))
print(power(2, 10))
print(power(exp=3, base=4))''', ""),
(I, "Recursion", "A function that calls itself – factorial and power.", '''def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def power(a, b):
    return 1 if b == 0 else a * power(a, b - 1)

print("5! =", factorial(5))
print("10! =", factorial(10))
print("2^8 =", power(2, 8))''', ""),
(I, "Lambda, map and filter", "Small anonymous functions.", '''nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
square = lambda x: x * x
print(square(9))
print(list(map(lambda x: x * 10, nums)))
print(list(filter(lambda x: x % 3 == 0, nums)))
names = ["Ravi", "amit", "Neha"]
print(sorted(names, key=lambda s: s.lower()))''', ""),
(I, "Star Pyramid Pattern", "Nested loops to print a pyramid.", '''rows = int(input("Rows: "))
for i in range(1, rows + 1):
    print(" " * (rows - i) + "* " * i)''', "5\n"),
(I, "Number Patterns", "Triangle of numbers and Floyd's triangle.", '''n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
print("Floyd's triangle:")
k = 1
for i in range(1, n + 1):
    print(" ".join(str(k + j) for j in range(i)))
    k += i''', ""),
(I, "Armstrong Numbers", "153 = 1³ + 5³ + 3³", '''def is_armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)

print("Armstrong numbers from 1 to 1000:")
print([n for n in range(1, 1001) if is_armstrong(n)])''', ""),
(I, "GCD and LCM", "Greatest common divisor and least common multiple.", '''import math
a = int(input("a: "))
b = int(input("b: "))

x, y = a, b
while y:
    x, y = y, x % y
print("GCD (loop) =", x)
print("GCD (math) =", math.gcd(a, b))
print("LCM        =", a * b // x)''', "24\n36\n"),
(I, "Bubble Sort", "Sort a list by swapping neighbours.", '''data = [64, 34, 25, 12, 22, 11, 90]
print("Before:", data)
n = len(data)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if data[j] > data[j + 1]:
            data[j], data[j + 1] = data[j + 1], data[j]
print("After :", data)''', ""),
(I, "Linear and Binary Search", "Find an item in a list.", '''def linear(lst, x):
    for i, v in enumerate(lst):
        if v == x:
            return i
    return -1

def binary(lst, x):
    low, high = 0, len(lst) - 1
    while low <= high:
        mid = (low + high) // 2
        if lst[mid] == x:
            return mid
        if lst[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return -1

nums = [3, 8, 15, 21, 34, 47, 59, 72]
print("Linear search 34 → index", linear(nums, 34))
print("Binary search 59 → index", binary(nums, 59))
print("Binary search 10 → index", binary(nums, 10))''', ""),
(I, "Matrix Addition and Multiplication", "Nested lists as matrices.", '''A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
add = [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]
mul = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
print("A + B:")
for row in add:
    print(row)
print("A x B:")
for row in mul:
    print(row)''', ""),
(I, "Exception Handling", "try, except, else and finally.", '''values = ["10", "0", "abc"]
for v in values:
    try:
        n = int(v)
        result = 100 / n
    except ValueError:
        print(v, "→ Error: not a number")
    except ZeroDivisionError:
        print(v, "→ Error: cannot divide by zero")
    else:
        print(v, "→ 100 /", n, "=", result)
    finally:
        print("   checked", v)''', ""),
(A, "File Handling – Write and Read", "Create a text file, write lines and read them back.", '''with open("students.txt", "w") as f:
    f.write("Amit,78\\n")
    f.write("Neha,92\\n")
    f.write("Ravi,65\\n")

with open("students.txt", "a") as f:
    f.write("Pooja,88\\n")

with open("students.txt") as f:
    for line in f:
        name, marks = line.strip().split(",")
        print(f"{name:<6} {marks}")''', ""),
(A, "Class and Object", "A Student class with methods.", '''class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def percentage(self):
        return sum(self.marks) / len(self.marks)

    def show(self):
        print(f"{self.name}: {self.percentage():.2f}%")

s1 = Student("Amit", [78, 85, 90])
s2 = Student("Neha", [92, 88, 95])
s1.show()
s2.show()''', ""),
(A, "Inheritance", "A child class reuses the parent class.", '''class Person:
    def __init__(self, name):
        self.name = name

    def intro(self):
        return "I am " + self.name

class Trainee(Person):
    def __init__(self, name, trade):
        super().__init__(name)
        self.trade = trade

    def intro(self):                      # method overriding
        return super().intro() + ", trainee of " + self.trade

print(Person("Mr. Patil").intro())
print(Trainee("Kiran", "COPA").intro())''', ""),
(A, "Bank Account (Encapsulation)", "Deposit, withdraw and a private balance.", '''class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance          # private

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited {amount}. Balance: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount}. Balance: {self.__balance}")

acc = BankAccount("Sagar", 1000)
acc.deposit(500)
acc.withdraw(300)
acc.withdraw(5000)''', ""),
(A, "math and statistics Modules", "Use built-in modules.", '''import math
import statistics as st

print("sqrt(144) =", math.sqrt(144))
print("pi        =", round(math.pi, 4))
print("ceil(4.2) =", math.ceil(4.2), " floor(4.8) =", math.floor(4.8))
print("10!       =", math.factorial(10))
marks = [78, 85, 92, 65, 85, 70]
print("Mean   :", round(st.mean(marks), 2))
print("Median :", st.median(marks))
print("Mode   :", st.mode(marks))''', ""),
(A, "Formatted Report with f-strings", "Neat columns using format specifiers.", '''items = [("Notebook", 3, 45.0), ("Pen", 10, 10.0), ("Calculator", 1, 499.5)]
print(f"{'Item':<12}{'Qty':>5}{'Rate':>10}{'Amount':>10}")
print("-" * 37)
total = 0
for name, qty, rate in items:
    amount = qty * rate
    total += amount
    print(f"{name:<12}{qty:>5}{rate:>10.2f}{amount:>10.2f}")
print("-" * 37)
print(f"{'Total':<27}{total:>10.2f}")''', ""),
(A, "Word Frequency (collections.Counter)", "Count how many times each word appears.", '''from collections import Counter

text = """python is easy python is powerful
learn python at iti and practise python daily"""
words = text.split()
count = Counter(words)
print("Total words:", len(words))
for word, n in count.most_common(4):
    print(f"{word:<10} {n}")''', ""),
(A, "Regular Expressions – Validate Input", "Check e-mail and mobile numbers with re.", '''import re

emails = ["amit@gmail.com", "neha.iti@yahoo.in", "wrong@", "test@site"]
mobiles = ["9876543210", "12345", "8888888888"]
email_re = r"^[\\w.]+@[\\w]+\\.[a-z]{2,}$"
for e in emails:
    print(f"{e:<20}", "valid" if re.match(email_re, e) else "invalid")
for m in mobiles:
    print(f"{m:<20}", "valid" if re.fullmatch(r"[6-9]\\d{9}", m) else "invalid")''', ""),
(A, "JSON Data", "Convert Python data to JSON text and back.", '''import json

student = {"name": "Kiran", "trade": "COPA", "marks": [78, 85, 90], "passed": True}
text = json.dumps(student)
print("JSON:", text)
data = json.loads(text)
print("Name from JSON:", data["name"])
print(json.dumps(student, indent=2))''', ""),
(A, "Generators and yield", "Produce values one at a time.", '''def countdown(n):
    while n > 0:
        yield n
        n -= 1

def even_numbers(limit):
    for i in range(0, limit + 1, 2):
        yield i

for x in countdown(5):
    print(x, end=" ")
print("Go!")
print(list(even_numbers(20)))
squares = (x * x for x in range(6))     # generator expression
print(sum(squares))''', ""),
(A, "Decorators", "Add extra work to a function without changing it.", '''def log(func):
    def wrapper(*args):
        print("Calling", func.__name__, "with", args)
        result = func(*args)
        print("Result:", result)
        return result
    return wrapper

@log
def add(a, b):
    return a + b

@log
def area(r):
    return round(3.1416 * r * r, 2)

add(5, 7)
area(3)''', ""),
(A, "Mini Project – Student Result System", "Read students, calculate results and print a merit list.", '''def grade(p):
    return "A" if p >= 75 else "B" if p >= 60 else "C" if p >= 50 else "D" if p >= 40 else "F"

n = int(input("Number of students: "))
students = []
for i in range(n):
    name = input(f"Name of student {i + 1}: ")
    marks = [int(x) for x in input("Marks of 3 subjects (space separated): ").split()]
    total = sum(marks)
    per = total / len(marks)
    result = "PASS" if min(marks) >= 40 else "FAIL"
    students.append((name, total, per, grade(per), result))

students.sort(key=lambda s: s[1], reverse=True)
print()
print(f"{'Rank':<5}{'Name':<10}{'Total':>6}{'%':>8}{'Grade':>7}{'Result':>8}")
print("-" * 44)
for rank, (name, total, per, g, res) in enumerate(students, 1):
    print(f"{rank:<5}{name:<10}{total:>6}{per:>8.2f}{g:>7}{res:>8}")
print("-" * 44)
print("Class topper:", students[0][0])''', "3\nAmit\n78 85 90\nNeha\n92 88 95\nRavi\n35 60 52\n"),
]
