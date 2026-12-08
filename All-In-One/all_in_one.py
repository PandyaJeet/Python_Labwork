"""
=====================================================================
  ALL-IN-ONE PYTHON PROGRAM
  CAUE302 Python Programming  |  Roll No: 24BCA095
=====================================================================

One program that shows every topic of the course, in the same order
as the class manuals and the assignments:

   1. Basics        print, comments, variables, data types, input,
                    type conversion
   2. Operators     arithmetic, assignment, comparison, logical,
                    bitwise, membership, identity
   3. Decisions     if, if-else, if-elif-else, nested if
   4. Loops         while, for, range, break, continue, pass, loop-else
   5. Strings       indexing, slicing, string methods
   6. Lists and tuples
   7. Dictionaries and sets
   8. Functions     built-in, user-defined, return, default, keyword,
                    *args, **kwargs
   9. OOP           class, object, __init__, self, class variable,
                    __str__, single / multilevel / multiple /
                    hierarchical inheritance, super(), overriding,
                    polymorphism, abstract class
  10. Mini project  a student report card that uses everything together

How to run:   python all_in_one.py
Then type a number from the menu. 11 runs all the topics one by one.
"""

from abc import ABC, abstractmethod   # needed for the abstract class in topic 9

CURRENT_YEAR = 2026                   # used to work out the age in topic 1


# A small helper that prints a title, so the output is easy to read.
# Every topic below starts by calling it.
def heading(title):
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


# =====================================================================
# 1. BASICS
# =====================================================================
def topic_basics():
    heading("1. BASICS: print, variables, data types, input")

    # print() shows output. sep= goes between the values, end= goes at the end.
    print("Python", "Java", "C", sep=" | ")
    print("This line ends with a space,", end=" ")
    print("so this text stays on the same line.")

    # A variable is a name for a value. We do not write a type:
    # Python finds the type by itself. This is called dynamic typing.
    x = 10
    print("x =", x, "->", type(x))
    x = "ten"                          # the same name can hold a str later
    print("x =", x, "->", type(x))

    # Many variables in one line, and one value for many variables.
    a, b, c = 1, 2, 3
    p = q = r = 100
    print("a, b, c =", a, b, c, "| p, q, r =", p, q, r)

    # Swap two values without a third variable (Assignment-1 Q12).
    a, b = b, a
    print(f"After swap: a = {a}, b = {b}")

    # Every main data type, and the name Python gives it.
    # Can change (mutable): list, dict, set, bytearray.
    # Cannot change (immutable): int, float, complex, bool, str, tuple, frozenset, bytes.
    examples = [25, 3.14, 2 + 3j, "Krupa", True, None,
                [1, 2, 3], (1, 2, 3), range(1, 4),
                {"name": "Krupa"}, {1, 2, 3}, frozenset({1, 2}),
                b"hi", bytearray(2)]
    print()
    print("Value                    Type")
    for value in examples:
        print(f"{str(value):<24} {type(value).__name__}")

    # input() always gives text (a str). Convert it before doing maths.
    name = input("\nEnter your name: ").strip()
    if name == "":
        name = "Student"
    year = input("Enter your birth year: ").strip()
    if year.isdigit():
        age = CURRENT_YEAR - int(year)
        print(f"Hello {name}! You are about {age} years old.")
    else:
        print("The birth year must be a number, like 2005.")

    # More type conversion.
    print('int("12") + 1 =', int("12") + 1)
    print('float("2.5") * 2 =', float("2.5") * 2)
    print('str(99) + "1" =', str(99) + "1", "(joins text)")
    print("int(7.9) =", int(7.9), "(the decimal part is cut off)")
    print('list("abc") =', list("abc"))
    print("tuple([1, 2]) =", tuple([1, 2]))
    print("set([1, 1, 2]) =", set([1, 1, 2]), "(duplicates go away)")
    print("bool(0) =", bool(0), "| bool('hi') =", bool("hi"))


# =====================================================================
# 2. OPERATORS
# =====================================================================
def topic_operators():
    heading("2. OPERATORS")
    a = 20
    b = 3
    print("a =", a, "and b =", b)

    # Arithmetic operators (Assignment-1 Q8).
    print("a + b  =", a + b)
    print("a - b  =", a - b)
    print("a * b  =", a * b)
    print("a / b  =", round(a / b, 2), "(/ always gives a float)")
    print("a // b =", a // b, "(floor division: no decimal part)")
    print("a % b  =", a % b, "(remainder)")
    print("a ** b =", a ** b, "(power)")

    # Assignment operators change the variable itself.
    n = 10
    n += 5         # n = n + 5   -> 15
    n -= 3         # n = n - 3   -> 12
    n *= 2         # n = n * 2   -> 24
    n //= 5        # n = n // 5  -> 4
    n **= 2        # n = n ** 2  -> 16
    n %= 5         # n = n % 5   -> 1
    print("After += -= *= //= **= %= the value of n is", n)
    m = 10
    m /= 4         # /= always makes a float
    print("m = 10, then m /= 4 gives", m)

    # Comparison operators always give True or False.
    print("a > b:", a > b, "| a < b:", a < b, "| a == b:", a == b, "| a != b:", a != b)
    print("a >= 20:", a >= 20, "| b <= 2:", b <= 2)

    # Logical operators join conditions (Assignment-1 Q11).
    attendance = 80
    internal = 22
    eligible = attendance >= 75 and internal >= 20
    print("Eligible for exam (and):", eligible)
    print("Good in at least one (or):", attendance >= 90 or internal >= 20)
    print("Not eligible (not):", not eligible)

    # Bitwise operators work on the binary form: 5 is 101 and 3 is 011.
    print("bin(5) =", bin(5), "and bin(3) =", bin(3))
    print("5 & 3  =", 5 & 3, " (AND)")
    print("5 | 3  =", 5 | 3, " (OR)")
    print("5 ^ 3  =", 5 ^ 3, " (XOR)")
    print("~5     =", ~5, "(NOT)")
    print("5 << 1 =", 5 << 1, "(left shift)")
    print("5 >> 1 =", 5 >> 1, " (right shift)")

    # Membership operators: is the value inside? (Assignment-1 Q13)
    print("'P' in 'Python':", "P" in "Python")
    print("'z' not in 'Python':", "z" not in "Python")
    print("3 in [1, 2, 3]:", 3 in [1, 2, 3])

    # Identity operators: are both names the same object?
    list1 = [1, 2]
    list2 = [1, 2]
    list3 = list1
    print("list1 == list2:", list1 == list2, "(same values)")
    print("list1 is list2:", list1 is list2, "(two different lists)")
    print("list1 is list3:", list1 is list3, "(the same list)")
    print("id(list1) == id(list3):", id(list1) == id(list3))


# =====================================================================
# 3. DECISIONS
# =====================================================================
def topic_decisions():
    heading("3. DECISIONS: if, if-else, if-elif-else, nested if")

    text = input("Enter a whole number: ").strip()
    # A minus sign is allowed at the start, so we also check the rest.
    if text.isdigit() or (text[:1] == "-" and text[1:].isdigit()):
        n = int(text)

        # if-elif-else: Python checks from the top. Only the first True part runs.
        if n > 0:
            print(n, "is Positive")
        elif n < 0:
            print(n, "is Negative")
        else:
            print(n, "is Zero")

        # if-else: exactly one of the two parts runs.
        if n % 2 == 0:
            print(n, "is Even")
        else:
            print(n, "is Odd")

        # Simple if: runs only when the condition is True (Assignment-1 Q16).
        if n % 5 == 0:
            print(n, "is Divisible by 5")
    else:
        print("That is not a whole number.")

    # Nested if: an if inside another if (Assignment-1 Q18).
    age = 22
    salary = 30000
    if age >= 18:
        if salary >= 25000:
            print("Loan: Approved")
        else:
            print("Loan: Rejected, low salary")
    else:
        print("Loan: Not eligible, age below 18")

    # Grades: put the highest limit first.
    marks = 68
    if marks >= 75:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 40:
        grade = "C"
    else:
        grade = "F"
    print("Marks", marks, "-> Grade", grade)

    # Largest of three numbers (Assignment-1 Q17).
    x, y, z = 45, 89, 12
    if x >= y and x >= z:
        largest = x
    elif y >= z:
        largest = y
    else:
        largest = z
    print("Largest of", x, y, z, "is", largest)

    # Leap year with and / or (Assignment-1 Q27).
    year = 2024
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(year, "is a Leap Year")
    else:
        print(year, "is a Non-Leap Year")


# =====================================================================
# 4. LOOPS
# =====================================================================
def topic_loops():
    heading("4. LOOPS: while, for, range, break, continue, pass")

    # while loop: repeats while the condition is True (Assignment-1 Q21).
    i = 1
    total = 0
    while i <= 10:
        total += i
        i += 1                       # without this line the loop never stops
    print("Sum of 1 to 10 (while):", total)

    # Fibonacci series with while (Assignment-1 Q25).
    a, b = 0, 1
    count = 0
    print("Fibonacci (8 terms):", end=" ")
    while count < 8:
        print(a, end=" ")
        a, b = b, a + b
        count += 1
    print()

    # for loop with range(start, stop, step). The stop number is not included.
    print("range(5):", end=" ")
    for i in range(5):
        print(i, end=" ")
    print()
    print("Even numbers 2 to 20:", end=" ")
    for i in range(2, 21, 2):
        print(i, end=" ")
    print()
    print("Countdown:", end=" ")
    for i in range(5, 0, -1):
        print(i, end=" ")
    print()

    # Multiplication table (Assignment-1 Q22).
    n = 7
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

    # Factorial with a for loop (Assignment-1 Q24).
    num = 5
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    print("Factorial of", num, "=", fact)

    # Factors of a number (Assignment-1 Q28).
    num = 12
    print("Factors of", num, "are:", end=" ")
    for i in range(1, num + 1):
        if num % i == 0:
            print(i, end=" ")
    print()

    # Prime check with for, break and else (Practice Q29).
    # The else part of a loop runs only when the loop did NOT break.
    for num in [29, 15]:
        for i in range(2, num):
            if num % i == 0:
                print(num, "is Not a Prime Number")
                break
        else:
            print(num, "is a Prime Number")

    # continue skips one round. break stops the whole loop.
    print("Skip 3 with continue:", end=" ")
    for i in range(1, 6):
        if i == 3:
            continue
        print(i, end=" ")
    print()
    print("Stop at 3 with break:", end=" ")
    for i in range(1, 6):
        if i == 3:
            break
        print(i, end=" ")
    print()

    # pass does nothing. It only holds a place where some code must be.
    for i in range(3):
        pass
    print("pass ran 3 times and did nothing. i is now", i)

    # Nested loops: a loop inside a loop prints a star pattern.
    for row in range(1, 5):
        for star in range(row):
            print("*", end="")
        print()


# =====================================================================
# 5. STRINGS
# =====================================================================
def topic_strings():
    heading("5. STRINGS: indexing, slicing, methods")
    s = "Python Programming"
    print("s =", s)

    # Indexing: from the left 0, 1, 2 ... and from the right -1, -2 ...
    print("s[0] =", s[0], "| s[-1] =", s[-1], "| len(s) =", len(s))

    # Slicing: s[start:stop:step]. The stop index is not included.
    print("s[0:6] =", s[0:6])
    print("s[7:] =", s[7:])
    print("s[::2] =", s[::2])
    print("s[::-1] =", s[::-1], "(reverse, Assignment-2 Q6)")

    # A string cannot change. Every method gives back a NEW string.
    # s[0] = "J" would give: TypeError: 'str' object does not support item assignment
    print("upper():", s.upper())
    print("lower():", s.lower())
    print("title():", "python programming".title())
    print("capitalize():", "hello WORLD".capitalize())
    print("swapcase():", "Hello".swapcase())
    print("strip():", "   Hello World!   ".strip())
    print("replace():", s.replace("Python", "Java"))
    print("split(','):", "apple,banana,mango".split(","))
    print("join():", " - ".join(["apple", "banana", "mango"]))
    print("find('gram'):", s.find("gram"), "| find('z'):", s.find("z"), "(-1 = not found)")
    print("count('m'):", s.count("m"))
    print("startswith('Py'):", s.startswith("Py"), "| endswith('ing'):", s.endswith("ing"))
    print("'BCA2026'.isalnum():", "BCA2026".isalnum())
    print("'2026'.isdigit():", "2026".isdigit(), "| 'BCA'.isalpha():", "BCA".isalpha())
    print("'BCA'.isupper():", "BCA".isupper(), "| 'bca'.islower():", "bca".islower())
    print("'   '.isspace():", "   ".isspace())
    print(f"f-string with 2 decimals: {3.14159:.2f}")

    # Palindrome check, ignoring case and spaces (Practice Q3).
    sentence = "Never Odd Or Even"
    clean = sentence.replace(" ", "").lower()
    if clean == clean[::-1]:
        print(sentence, "-> It is a Palindrome")
    else:
        print(sentence, "-> It is not a Palindrome")

    # Count words and characters (Practice Q1).
    text = "Python is fun"
    print("Words:", len(text.split()))
    print("Characters (with spaces):", len(text))
    print("Characters (without spaces):", len(text.replace(" ", "")))

    # Count vowels, consonants, digits and spaces (Practice Q2).
    text = "Python 3 is Fun"
    vowels = 0
    consonants = 0
    digits = 0
    spaces = 0
    for ch in text:
        if ch.lower() in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
    print(text, "-> Vowels:", vowels, "| Consonants:", consonants,
          "| Digits:", digits, "| Spaces:", spaces)

    # Find a word and replace it (Practice Q4).
    text = "the cat and the hat"
    print("Occurrences of 'the':", text.count("the"))
    print("New sentence:", text.replace("the", "a"))


# =====================================================================
# 6. LISTS AND TUPLES
# =====================================================================
def topic_lists_tuples():
    heading("6. LISTS AND TUPLES")

    # A list [ ] keeps the order and can change (mutable).
    fruits = ["apple", "banana"]
    fruits.append("cherry")               # add one item at the end
    fruits.insert(1, "mango")             # add at index 1
    fruits.extend(["orange", "grape"])    # add many items
    print("After append, insert, extend:", fruits)
    fruits.remove("banana")               # remove by value
    last = fruits.pop()                   # remove the last item and get it back
    print("Removed 'banana' and popped", last, "->", fruits)
    print("index('cherry'):", fruits.index("cherry"), "| count('apple'):", fruits.count("apple"))
    print("fruits[1:3] =", fruits[1:3], "| 'mango' in fruits:", "mango" in fruits)

    marks = [75, 42, 90, 68, 85]
    print("\nMarks:", marks)
    print("sorted(marks):", sorted(marks), "(a new list; marks stays the same)")
    marks.sort()                          # sorts the list itself
    print("After sort():", marks)
    marks.sort(reverse=True)
    print("After sort(reverse=True):", marks)
    marks.reverse()                       # flips the order
    print("After reverse():", marks)
    print("len:", len(marks), "| sum:", sum(marks), "| min:", min(marks), "| max:", max(marks))
    average = sum(marks) / len(marks)
    print("Average:", average)

    # Count the marks above the average (Practice Q5).
    above = 0
    for m in marks:
        if m > average:
            above += 1
    print("Marks above average:", above)

    # copy() makes a new list. b = a would only give the SAME list a second name.
    backup = marks.copy()
    marks.clear()
    print("After clear(): marks =", marks, "| backup =", backup)

    # Split into even and odd lists (Assignment-2 Q12, Practice Q31).
    numbers = [12, 7, 15, 20, 9, 14]
    even = []
    odd = []
    for n in numbers:
        if n % 2 == 0:
            even.append(n)
        else:
            odd.append(n)
    print("\nEven Numbers List:", even, " Sum =", sum(even))
    print("Odd Numbers List:", odd, " Sum =", sum(odd))

    # Remove duplicates and keep the order (Assignment-2 Q13, Practice Q32).
    data = [10, 20, 10, 30, 20, 40]
    unique = []
    for n in data:
        if n not in unique:
            unique.append(n)
    print("List after removing duplicates:", unique)
    print("Duplicates removed:", len(data) - len(unique))

    # Largest and second largest without sort() (Practice Q7).
    largest = None
    second = None
    for n in unique:
        if largest is None or n > largest:
            second = largest
            largest = n
        elif second is None or n > second:
            second = n
    print("Largest:", largest, "| Second Largest:", second)

    # A tuple ( ) keeps the order but cannot change (immutable).
    colors = ("red", "green", "blue", "yellow")
    print("\nTuple:", colors)
    print("Element at Index 2:", colors[2], "| Index of 'blue':", colors.index("blue"),
          "| count('red'):", colors.count("red"))
    # colors[0] = "pink" would give: TypeError: 'tuple' object does not support item assignment

    # Tuple unpacking: one variable for each item (Assignment-2 Q9).
    student = (101, "Krupa Pathak", "BCA")
    roll_no, name, course = student
    print("Roll No:", roll_no, "| Name:", name, "| Course:", course)

    # To "change" a tuple: make a list, change the list, make a tuple again.
    temp = list(colors)
    temp.append("pink")
    colors = tuple(temp)
    print("New tuple:", colors)

    # A tuple with one item needs a comma.
    print("type((5)) =", type((5)).__name__, "| type((5,)) =", type((5,)).__name__)

    # Average of the numbers in a tuple (Assignment-2 Q15).
    nums = (10, 20, 30, 40)
    print("Average of", nums, "=", sum(nums) / len(nums))


# =====================================================================
# 7. DICTIONARIES AND SETS
# =====================================================================
def topic_dicts_sets():
    heading("7. DICTIONARIES AND SETS")

    # A dict stores key: value pairs. Keys are unique.
    student = {"roll": 101, "name": "Krupa", "course": "BCA"}
    print("Dict:", student)
    print("student['name'] =", student["name"])
    print("student.get('city', 'not given') =", student.get("city", "not given"))

    student["city"] = "Anand"                # add a new pair
    student["course"] = "BCA Sem 5"          # change a value
    student.update({"batch": 2024})          # add or change many pairs
    print("After adding and changing:", student)

    removed = student.pop("batch")           # remove a key and get its value back
    last_pair = student.popitem()            # remove the last added pair
    del student["roll"]                      # remove a key
    print("pop ->", removed, "| popitem ->", last_pair, "| after del:", student)

    print("keys():", list(student.keys()))
    print("values():", list(student.values()))
    for key, value in student.items():       # loop over the pairs
        print("  ", key, "->", value)
    print("'name' in student:", "name" in student, "(in checks the keys)")

    # Count each character (Assignment-2 Q21, Practice Q36).
    word = "programming"
    freq = {}
    for ch in word:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    print(f"\nCharacter count of '{word}':", freq)

    # Count each word with get() (Practice Q10).
    sentence = "to be or not to be"
    word_count = {}
    for w in sentence.split():
        word_count[w] = word_count.get(w, 0) + 1
    print("Word count:", word_count)

    # The month with the highest and lowest bill (Practice Q33).
    bills = {"January": 2200, "February": 1850, "March": 2400,
             "April": 1990, "May": 2100, "June": 1950}
    high = max(bills, key=bills.get)         # the key with the biggest value
    low = min(bills, key=bills.get)
    total = sum(bills.values())
    print("Highest Bill:", high, "- Rs.", bills[high])
    print("Lowest Bill:", low, "- Rs.", bills[low])
    print("Total:", total, "| Average:", round(total / len(bills), 2))

    # Merge two dicts and add the values of common keys (Practice Q12).
    d1 = {"a": 10, "b": 20, "c": 30}
    d2 = {"b": 5, "c": 15, "d": 40}
    merged = d1.copy()
    for key in d2:
        merged[key] = merged.get(key, 0) + d2[key]
    print("Merged:", merged)

    # A dict inside a dict (Practice Q23).
    books = {101: {"title": "Python Basics", "available": True}}
    books[101]["available"] = False
    print("Book 101:", books[101]["title"], "| available:", books[101]["available"])

    # A set { } has no order, no index and no duplicates.
    s = {1, 2, 3, 2, 1}
    print("\nSet:", s, "(duplicates removed)")
    s.add(4)                # add one item
    s.update([5, 6])        # add many items
    s.remove(6)             # gives an error if 6 is missing
    s.discard(99)           # gives no error if 99 is missing
    print("After add, update, remove, discard:", s)
    empty = set()           # {} would make an empty dict, not a set
    print("Empty set:", empty, "| type({}) is", type({}).__name__)

    a = {1, 2, 4, 5}
    b = {3, 4, 5, 6, 7}
    print("A =", a, "| B =", b)
    print("Union A | B:", a | b)
    print("Intersection A & B:", a & b)
    print("Difference A - B:", a - b)
    print("Symmetric difference A ^ B:", a ^ b)
    print("{4, 5} is a subset of A:", {4, 5} <= a)

    # Absent students = all students - present students (Assignment-2 Q24).
    all_rolls = {101, 102, 103, 104, 105, 106}
    present = {101, 103, 104, 106}
    print("Absent Students:", all_rolls - present)

    # A frozenset is a set that cannot change.
    courses = frozenset({"BCA", "MCA"})
    print("'BCA' in the frozenset:", "BCA" in courses)


# =====================================================================
# 8. FUNCTIONS
# These functions are used in topic 8, and get_grade() is also used
# in the mini project.
# =====================================================================

# No return: the function only prints, so it gives back None (Assignment-2 Q25).
def greet_user(name):
    print(f"Welcome to Python Programming, {name}!")


# return sends a value back to the caller (Assignment-2 Q26).
def square_number(num):
    return num * num


# rate and time have default values, so they can be left out (Assignment-2 Q28).
def calculate_simple_interest(principal, rate=7.5, time=1):
    return principal * rate * time / 100


# BMI = weight / height squared, rounded to 2 places (Assignment-2 Q29).
def calculate_bmi(weight, height):
    return round(weight / height ** 2, 2)


# *numbers collects any number of values into a tuple (Assignment-2 Q30).
def multiply_all(*numbers):
    result = 1
    for n in numbers:
        result *= n
    return result


# **details collects name=value pairs into a dict.
def show_profile(**details):
    for key, value in details.items():
        print("  ", key, ":", value)


# A function can return many values. They come back as a tuple.
def min_max_average(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


# The grade for a percentage. The mini project uses this too.
def get_grade(percent):
    if percent >= 75:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 40:
        return "C"
    else:
        return "F"


# Percentage, grade and pass/fail status of a list of marks (Assignment-2 Q32).
def calculate_grade(marks_list):
    percentage = sum(marks_list) / len(marks_list)
    grade = get_grade(percentage)
    if grade == "F":
        status = "FAILED"
    else:
        status = "PASSED"
    return percentage, grade, status


# One function for 4 operations (Assignment-2 Q31).
def calculator(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "cannot divide by zero"
        return a / b
    else:
        return "unknown operator"


def topic_functions():
    heading("8. FUNCTIONS")

    # Built-in functions are ready to use. No import is needed.
    values = [-12, 45, 3, -99, 78]
    print("values =", values)
    print("len:", len(values), "| sum:", sum(values), "| min:", min(values), "| max:", max(values))
    print("abs(-12.5):", abs(-12.5), "| round(45.876, 2):", round(45.876, 2))
    names = ["Krupa", "Alice", "David", "Bob"]
    print("Ascending:", sorted(names))                   # Assignment-2 Q27
    print("Descending:", sorted(names, reverse=True))
    print("type(3.5):", type(3.5), "| id(values):", id(values))
    for position, name in enumerate(["Amit", "Riya"], start=1):
        print("enumerate ->", position, name)
    for name, mark in zip(["Amit", "Riya"], [80, 92]):
        print("zip ->", name, mark)
    numbers = list(map(int, "10 20 30".split()))       # how we read many numbers from input()
    print("list(map(int, '10 20 30'.split())):", numbers)
    print("list(range(1, 6)):", list(range(1, 6)))

    # User-defined functions.
    print()
    greet_user("Krupa")
    print("Square =", square_number(6))
    print("Interest 1 =", calculate_simple_interest(10000))                    # defaults used
    print("Interest 2 =", calculate_simple_interest(10000, rate=8.0, time=3))  # keyword arguments
    print("Interest 3 =", calculate_simple_interest(time=2, principal=5000))   # any order with keywords
    print("BMI =", calculate_bmi(70, 1.75))
    print("Output 1 =", multiply_all(2, 3, 4))
    print("Output 2 =", multiply_all(5, 10))
    print("show_profile():")
    show_profile(sid="24BCA095", branch="BCA", city="Anand")
    low, high, avg = min_max_average([80, 75, 90, 85, 70])
    print("min, max, average =", low, high, avg)
    percentage, grade, status = calculate_grade([80, 75, 90, 85, 70])
    print(f"Percentage: {percentage}% | Grade: {grade} | Status: {status}")
    for op in ["+", "-", "*", "/"]:
        print("Result: 10", op, "20 =", calculator(10, 20, op))

    # A function with no return gives back None.
    result = greet_user("Rohan")
    print("greet_user() gave back:", result)


# =====================================================================
# 9. OOP CLASSES
# They are used in topic 9. Person is used again in the mini project.
# =====================================================================

# a) Class, object, __init__, self and methods (Assignment-3 Q6).
class BankAccount:
    def __init__(self, holder, balance):    # runs by itself when an object is made
        self.holder = holder                 # self = the object being made
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance to withdraw", amount)
        else:
            self.balance -= amount

    def display_balance(self):
        print(self.holder, "-> Current Balance:", self.balance)


# b) Class variable and __str__ (Practice Q16, Assignment-3 Q9).
class Book:
    count = 0                                # class variable: shared by all books

    def __init__(self, title, author):
        self.title = title                   # instance variables: each book has its own
        self.author = author
        Book.count += 1                      # change a class variable through the class name

    def __str__(self):                       # print(book) uses this. It must return a str.
        return f"Title: {self.title}, Author: {self.author}"


# c) Single inheritance, super() and overriding (Assignment-3 Q3, Practice Q17).
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name, "| Age:", self.age)


class Teacher(Person):                       # Teacher gets everything Person has
    def __init__(self, name, age, subject):
        super().__init__(name, age)          # let the parent class set name and age
        self.subject = subject

    def display(self):                       # overriding: same name as the parent's method
        super().display()                    # first run the parent's version
        print("Subject:", self.subject)


# d) Multilevel inheritance: Vehicle -> Car -> SportsCar (Assignment-3 Q4).
class Vehicle:
    def start(self):
        print("Vehicle Engine Started.")


class Car(Vehicle):
    def open_doors(self):
        print("Car Doors Opened.")


class SportsCar(Car):
    def turbo(self):
        print("SportsCar Turbo Activated.")


# e) Multiple inheritance: Father + Mother -> Child (Assignment-3 Q5).
class Father:
    def father_skill(self):
        return "Programming"


class Mother:
    def mother_skill(self):
        return "Designing"


class Child(Father, Mother):                 # two parents
    def child_skills(self):
        return self.father_skill() + " and " + self.mother_skill()


# f) Hierarchical inheritance, overriding and polymorphism:
#    Employee -> Manager, Developer, Intern (Practice Q25).
class Employee:
    def __init__(self, name, base_salary=0):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary


class Manager(Employee):
    def calculate_salary(self):              # overriding
        bonus = self.base_salary * 20 / 100  # 20% bonus
        return self.base_salary + bonus


class Developer(Employee):
    def calculate_salary(self):
        bonus = self.base_salary * 10 / 100  # 10% bonus
        return self.base_salary + bonus


class Intern(Employee):
    def calculate_salary(self):
        return 15000                         # a fixed stipend


# g) Abstract class (Practice Q26 and Q37).
class Shape(ABC):                            # inheriting ABC makes it abstract
    @abstractmethod
    def area(self):                          # every child class MUST write area()
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(3.14 * self.radius * self.radius, 2)


class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


def topic_oop():
    heading("9. OOP: classes, objects, inheritance, polymorphism, abstract class")

    print("--- a) Class, object, __init__, self ---")
    account = BankAccount("Jeet", 1000)      # account is an object of the class BankAccount
    account.deposit(500)
    account.withdraw(200)
    account.display_balance()                # 1000 + 500 - 200 = 1300
    account.withdraw(5000)

    print("\n--- b) Class variable and __str__ ---")
    b1 = Book("Python", "Krupa Pathak")
    b2 = Book("Java", "James Gosling")
    print(b1)                                # print() calls __str__
    print(b2)
    print("Books made so far:", Book.count, "(it keeps growing if you run this topic again)")

    print("\n--- c) Single inheritance, super(), overriding ---")
    t = Teacher("Krupa", 35, "Python")
    t.display()
    print("isinstance(t, Person):", isinstance(t, Person), "(a Teacher is also a Person)")

    print("\n--- d) Multilevel inheritance ---")
    car = SportsCar()
    car.start()                              # from Vehicle, the grandparent
    car.open_doors()                         # from Car, the parent
    car.turbo()                              # its own method

    print("\n--- e) Multiple inheritance ---")
    kid = Child()
    print("Father's Skill:", kid.father_skill())
    print("Mother's Skill:", kid.mother_skill())
    print("Child's Skills:", kid.child_skills())

    print("\n--- f) Hierarchical inheritance and polymorphism ---")
    staff = [Manager("Amit", 50000), Developer("Riya", 50000), Intern("Karan")]
    total = 0
    for e in staff:                          # the same call does different work = polymorphism
        salary = e.calculate_salary()
        print(f"{e.name} ({type(e).__name__}) Salary = {salary}")
        total += salary
    print("Total Payroll =", total)

    print("\n--- g) Abstract class ---")
    shapes = [Circle(7), Rectangle(4, 5)]
    for shape in shapes:
        print(type(shape).__name__, "Area:", shape.area())
    # Shape() cannot be made, because area() has no code in Shape.
    # try / except catches the error, so the program keeps running.
    try:
        Shape()
    except TypeError as error:
        print("Shape() ->", error)


# =====================================================================
# 10. MINI PROJECT: STUDENT REPORT CARD
# Uses: tuple, list, dict, set, string methods, loops, if-elif,
# functions (get_grade), a class that inherits Person, __str__, input().
# =====================================================================

SUBJECTS = ("Python", "DBMS", "Java")        # a tuple: the subject names never change


class Student(Person):                       # inherits name and age from Person
    def __init__(self, roll, name, age, marks):
        super().__init__(name, age)
        self.roll = roll
        self.marks = marks                   # a list of 3 marks, in SUBJECTS order

    def total(self):
        return sum(self.marks)

    def percentage(self):
        return round(self.total() / len(self.marks), 2)

    def grade(self):
        return get_grade(self.percentage())

    def __str__(self):
        return (f"{self.roll} | {self.name:<12} | Total: {self.total()} | "
                f"{self.percentage()}% | Grade: {self.grade()}")


def mini_project():
    heading("10. MINI PROJECT: STUDENT REPORT CARD")

    students = [
        Student(101, "Krupa", 20, [80, 70, 95]),
        Student(102, "Rohan", 21, [55, 38, 60]),
        Student(103, "Meera", 20, [35, 45, 30]),
        Student(104, "Aarav", 19, [95, 88, 91]),
    ]

    # Let the user add one more student. Pressing Enter skips this.
    name = input("Add a student? Type a name, or press Enter to skip: ").strip().title()
    if name != "":
        if name.replace(" ", "").isalpha():
            parts = input("Marks of Python, DBMS and Java (like 70 80 90): ").split()
            ok = len(parts) == 3
            for p in parts:
                if not p.isdigit() or int(p) > 100:
                    ok = False
                    break
            if ok:
                roll = 101 + len(students)
                students.append(Student(roll, name, 20, list(map(int, parts))))
                print("Added", name, "with roll number", roll)
            else:
                print("Marks must be 3 whole numbers from 0 to 100. Student not added.")
        else:
            print("A name can have only letters and spaces. Student not added.")

    # 1) The report of every student. print() uses __str__.
    print("\nREPORT CARD")
    for s in students:
        print(s)

    # 2) Topper, class average and failed students (Practice Q21).
    topper = students[0]
    total_percent = 0
    failed = []
    for s in students:
        total_percent += s.percentage()
        if s.percentage() > topper.percentage():
            topper = s
        if s.grade() == "F":
            failed.append(s.name)
    print("\nTopper:", topper.name, f"({topper.percentage()}%)")
    print(f"Class Average: {round(total_percent / len(students), 2)}%")
    print("Failed Students:", len(failed), failed)

    # 3) The best student in each subject, kept in a dict: subject -> [name, mark].
    best = {}
    for i in range(len(SUBJECTS)):
        subject = SUBJECTS[i]
        for s in students:
            if subject not in best or s.marks[i] > best[subject][1]:
                best[subject] = [s.name, s.marks[i]]
    for subject in best:
        print(f"Best in {subject}: {best[subject][0]} ({best[subject][1]})")

    # 4) Sets: who passed (40 or more) in Python and in DBMS.
    passed_python = set()
    passed_dbms = set()
    for s in students:
        if s.marks[0] >= 40:
            passed_python.add(s.name)
        if s.marks[1] >= 40:
            passed_dbms.add(s.name)
    print("\nPassed both Python and DBMS:", sorted(passed_python & passed_dbms))
    print("Passed only Python:", sorted(passed_python - passed_dbms))
    print("Passed at least one of them:", sorted(passed_python | passed_dbms))

    # 5) Search by roll number with a dict: roll -> student (Practice Q34).
    by_roll = {}
    for s in students:
        by_roll[s.roll] = s
    roll = input("\nSearch a roll number (like 102): ").strip()
    if roll.isdigit() and int(roll) in by_roll:
        found = by_roll[int(roll)]
        print("Found:", found)
        print("Email:", found.name.lower().replace(" ", ".") + "@charusat.edu.in")
    else:
        print("Student not found")


# =====================================================================
# MENU: the program starts at main() at the very bottom
# =====================================================================
def show_menu():
    print()
    print("*" * 44)
    print("        ALL-IN-ONE PYTHON PROGRAM")
    print("*" * 44)
    print(" 1. Basics            2. Operators")
    print(" 3. Decisions         4. Loops")
    print(" 5. Strings           6. Lists and tuples")
    print(" 7. Dicts and sets    8. Functions")
    print(" 9. OOP              10. Mini project")
    print("11. Run all topics    0. Exit")


def main():
    while True:                              # the menu keeps coming back until 0
        show_menu()
        choice = input("Choice: ").strip()   # keep it as text, so a letter cannot crash it
        if choice == "1":
            topic_basics()
        elif choice == "2":
            topic_operators()
        elif choice == "3":
            topic_decisions()
        elif choice == "4":
            topic_loops()
        elif choice == "5":
            topic_strings()
        elif choice == "6":
            topic_lists_tuples()
        elif choice == "7":
            topic_dicts_sets()
        elif choice == "8":
            topic_functions()
        elif choice == "9":
            topic_oop()
        elif choice == "10":
            mini_project()
        elif choice == "11":
            topic_basics()
            topic_operators()
            topic_decisions()
            topic_loops()
            topic_strings()
            topic_lists_tuples()
            topic_dicts_sets()
            topic_functions()
            topic_oop()
            mini_project()
        elif choice == "0":
            print("Thank you! All the best for the exam.")
            break
        else:
            print("Invalid choice. Type a number from 0 to 11.")


main()
