"""
CAUE302 Python Programming | Internal Practical Practice Questions
Simple solutions to all 39 questions in one file.

Roll No: 24BCA095 | BCA Semester-V
Smt. Chandaben Mohanbhai Patel Institute of Computer Applications, CHARUSAT

Every question is one function: q1() for question 1, q2() for question 2,
and so on. The question, its sample input and its expected output are
written as comments above each function.

How to run:   python 24BCA095_Internal_Practice_Solutions.py
Then type a question number from 1 to 39. Type 0 to stop.
Type a list with spaces between the numbers, like: 1 2 3 4 5
"""

from abc import ABC, abstractmethod   # used by the abstract classes in Q26 and Q37


# ======================================================================
# Q1. Write a Python program to accept a sentence from the user and
#     display the number of words, the total characters including
#     spaces, and the total characters excluding spaces.
#
#   Sample input:
#     Enter sentence: Python is fun
#   Expected output:
#     Words: 3
#     Characters (with spaces): 13
#     Characters (without spaces): 11
# ======================================================================
def q1():
    sentence = input("Enter sentence: ")

    words = sentence.split()                      # split() breaks the sentence into words
    without_spaces = sentence.replace(" ", "")    # remove every space

    print("Words:", len(words))
    print("Characters (with spaces):", len(sentence))
    print("Characters (without spaces):", len(without_spaces))


# ======================================================================
# Q2. Write a Python program to accept a string and count the number of
#     vowels, consonants, digits and spaces present in it using a loop
#     and string methods (isalpha(), isdigit(), isspace()).
#
#   Sample input:
#     Enter string: Python 3 is Fun
#   Expected output:
#     Vowels: 3
#     Consonants: 8
#     Digits: 1
#     Spaces: 3
# ======================================================================
def q2():
    text = input("Enter string: ")

    vowels = 0
    consonants = 0
    digits = 0
    spaces = 0

    for ch in text:
        if ch.isalpha():                  # a letter
            if ch.lower() in "aeiou":
                vowels += 1
            else:
                consonants += 1
        elif ch.isdigit():                # a number
            digits += 1
        elif ch.isspace():                # a space
            spaces += 1

    print("Vowels:", vowels)
    print("Consonants:", consonants)
    print("Digits:", digits)
    print("Spaces:", spaces)


# ======================================================================
# Q3. Write a Python program to check whether a sentence is a
#     palindrome. Ignore letter case and spaces while checking. Use
#     slicing [::-1] to reverse the cleaned string.
#
#   Sample input:
#     Enter sentence: Never Odd Or Even
#   Expected output:
#     Cleaned string: neveroddoreven
#     Result: It is a Palindrome
# ======================================================================
def q3():
    sentence = input("Enter sentence: ")

    cleaned = sentence.replace(" ", "").lower()   # ignore spaces and case
    print("Cleaned string:", cleaned)

    if cleaned == cleaned[::-1]:                  # [::-1] reverses the string
        print("Result: It is a Palindrome")
    else:
        print("Result: It is not a Palindrome")


# ======================================================================
# Q4. Write a Python program to accept a sentence, a word to search and
#     a replacement word. Display how many times the word occurs and the
#     sentence after replacing all occurrences.
#
#   Sample input:
#     Enter sentence: the cat and the hat
#     Enter word to find: the
#     Enter replacement: a
#   Expected output:
#     Occurrences: 2
#     New sentence: a cat and a hat
# ======================================================================
def q4():
    sentence = input("Enter sentence: ")
    word = input("Enter word to find: ")
    replacement = input("Enter replacement: ")

    print("Occurrences:", sentence.count(word))
    print("New sentence:", sentence.replace(word, replacement))


# ======================================================================
# Q5. Write a Python program to accept marks of 5 subjects into a list.
#     Display the highest mark, lowest mark, average, and the number of
#     subjects in which the marks are above the average.
#
#   Sample input:
#     Enter marks: 45 78 62 90 55
#   Expected output:
#     Highest: 90
#     Lowest: 45
#     Average: 66.0
#     Marks above average: 2
# ======================================================================
def q5():
    marks = list(map(int, input("Enter marks: ").split()))   # "45 78 62" -> [45, 78, 62]

    average = sum(marks) / len(marks)

    above = 0
    for m in marks:
        if m > average:
            above += 1

    print("Highest:", max(marks))
    print("Lowest:", min(marks))
    print("Average:", average)
    print("Marks above average:", above)


# ======================================================================
# Q6. Write a Python program that accepts two lists and displays the
#     elements common to both lists, the elements only in the first
#     list, and the elements only in the second list.
#
#   Sample input:
#     List 1: [1, 2, 3, 4, 5]
#     List 2: [4, 5, 6, 7]
#   Expected output:
#     Common: [4, 5]
#     Only in List 1: [1, 2, 3]
#     Only in List 2: [6, 7]
# ======================================================================
def q6():
    list1 = list(map(int, input("List 1: ").split()))
    list2 = list(map(int, input("List 2: ").split()))

    common = []
    only1 = []
    only2 = []

    for x in list1:
        if x in list2:
            common.append(x)
        else:
            only1.append(x)

    for x in list2:
        if x not in list1:
            only2.append(x)

    print("Common:", common)
    print("Only in List 1:", only1)
    print("Only in List 2:", only2)


# ======================================================================
# Q7. Write a Python program to accept a list of numbers, remove the
#     duplicates (keeping the original order) and find the second
#     largest number without using the sort() method.
#
#   Sample input:
#     List: [12, 45, 45, 30, 8]
#   Expected output:
#     Unique List: [12, 45, 30, 8]
#     Second Largest: 30
# ======================================================================
def q7():
    numbers = list(map(int, input("List: ").split()))

    unique = []
    for n in numbers:
        if n not in unique:               # add a number only the first time we see it
            unique.append(n)

    largest = max(unique)
    second = None
    for n in unique:
        if n != largest:
            if second is None or n > second:
                second = n

    print("Unique List:", unique)
    print("Second Largest:", second)


# ======================================================================
# Q8. Write a Python program to accept a list of integers and create
#     three separate lists for positive numbers, negative numbers and
#     count of zeros.
#
#   Sample input:
#     List: [5, -3, 0, 8, -1, 0, 2]
#   Expected output:
#     Positive: [5, 8, 2]
#     Negative: [-3, -1]
#     Zeros: 2
# ======================================================================
def q8():
    numbers = list(map(int, input("List: ").split()))

    positive = []
    negative = []
    zeros = 0

    for n in numbers:
        if n > 0:
            positive.append(n)
        elif n < 0:
            negative.append(n)
        else:
            zeros += 1

    print("Positive:", positive)
    print("Negative:", negative)
    print("Zeros:", zeros)


# ======================================================================
# Q9. Write a Python program to store marks of 3 subjects in a
#     dictionary (subject as key). Display the total, percentage and the
#     subject in which the student scored the highest.
#
#   Sample input:
#     Python: 78
#     DBMS: 85
#     Java: 69
#   Expected output:
#     Total: 232
#     Percentage: 77.33
#     Highest Subject: DBMS (85)
# ======================================================================
def q9():
    marks = {}
    for i in range(3):
        subject = input("Subject: ")
        mark = int(input("Marks: "))
        marks[subject] = mark

    total = sum(marks.values())
    percentage = round(total / 3, 2)
    highest = max(marks, key=marks.get)        # the key (subject) with the biggest value (mark)

    print("Total:", total)
    print("Percentage:", percentage)
    print(f"Highest Subject: {highest} ({marks[highest]})")


# ======================================================================
# Q10. Write a Python program to accept a sentence and count how many
#     times each word appears using a dictionary. Convert the sentence
#     to lowercase first.
#
#   Sample input:
#     Enter sentence: to be or not to be
#   Expected output:
#     {'to': 2, 'be': 2, 'or': 1, 'not': 1}
# ======================================================================
def q10():
    sentence = input("Enter sentence: ").lower()

    count = {}
    for word in sentence.split():
        if word in count:
            count[word] += 1
        else:
            count[word] = 1

    print(count)


# ======================================================================
# Q11. A shop has stock = {'pen': 50, 'book': 20, 'bag': 5}. Accept a
#     product name and quantity to sell. If the product exists and stock
#     is enough, reduce the stock; otherwise display a suitable message.
#
#   Sample input:
#     Product: book
#     Quantity: 8
#
#     Product: bag
#     Quantity: 10
#
#     Product: laptop
#   Expected output:
#     Sale successful. Remaining stock of book: 12
#
#     Insufficient stock. Available: 5
#
#     Product not found
# ======================================================================
def q11():
    stock = {"pen": 50, "book": 20, "bag": 5}

    for i in range(3):                    # 3 sales, like the sample (one sale is enough in the exam)
        product = input("Product: ")
        if product in stock:
            quantity = int(input("Quantity: "))
            if quantity <= stock[product]:
                stock[product] -= quantity
                print("Sale successful. Remaining stock of", product + ":", stock[product])
            else:
                print("Insufficient stock. Available:", stock[product])
        else:
            print("Product not found")


# ======================================================================
# Q12. Write a Python program to merge two dictionaries. If a key is
#     present in both, add the values of that key.
#
#   Sample input:
#     d1 = {'a': 10, 'b': 20, 'c': 30}
#     d2 = {'b': 5, 'c': 15, 'd': 40}
#   Expected output:
#     {'a': 10, 'b': 25, 'c': 45, 'd': 40}
# ======================================================================
def q12():
    d1 = {"a": 10, "b": 20, "c": 30}
    d2 = {"b": 5, "c": 15, "d": 40}

    result = d1.copy()                    # start with a copy of d1
    for key in d2:
        if key in result:
            result[key] += d2[key]        # the key is in both: add the values
        else:
            result[key] = d2[key]         # a new key: just add it

    print(result)


# ======================================================================
# Q13. Given a dictionary of employee names and salaries, display
#     employees having salary above 30000 and give them a 10% raise.
#     Store the updated salaries in a new dictionary.
#
#   Sample input:
#     salaries = {'Amit': 25000, 'Riya': 40000, 'Karan': 35000}
#   Expected output:
#     Eligible for raise: Riya, Karan
#     New Salaries: {'Riya': 44000.0, 'Karan': 38500.0}
# ======================================================================
def q13():
    salaries = {"Amit": 25000, "Riya": 40000, "Karan": 35000}

    new_salaries = {}
    for name in salaries:
        if salaries[name] > 30000:
            new_salaries[name] = salaries[name] + salaries[name] * 10 / 100   # 10% raise

    print("Eligible for raise:", ", ".join(new_salaries.keys()))
    print("New Salaries:", new_salaries)


# ======================================================================
# Q14. Write a menu-driven program using a dictionary (name as key, phone
#     number as value) with options: 1. Add contact 2. Search contact 3.
#     Delete contact 4. Display all 5. Exit. The program should run
#     until the user chooses Exit.
#
#   Sample input:
#     Choice: 1
#     Name: Krupa
#     Phone: 9876543210
#     Choice: 2
#     Name: Krupa
#     Choice: 2
#     Name: Rohan
#     Choice: 5
#   Expected output:
#     Contact added.
#     Krupa -> 9876543210
#     Contact not found.
#     Thank you!
#
#   Note:
#     The run below also uses option 4 (display all) and option 3
#     (delete).
# ======================================================================
def q14():
    contacts = {}

    while True:
        print("1. Add contact  2. Search contact  3. Delete contact  4. Display all  5. Exit")
        choice = input("Choice: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            contacts[name] = phone
            print("Contact added.")

        elif choice == "2":
            name = input("Name: ")
            if name in contacts:
                print(name, "->", contacts[name])
            else:
                print("Contact not found.")

        elif choice == "3":
            name = input("Name: ")
            if name in contacts:
                del contacts[name]
                print("Contact deleted.")
            else:
                print("Contact not found.")

        elif choice == "4":
            for name in contacts:
                print(name, "->", contacts[name])

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice")


# ======================================================================
# Q15. Create a class Student with attributes name, roll_no and marks (a
#     list of 3 marks). Add a method percentage() that returns the
#     percentage and a method display() that prints the details.
#
#   Sample input:
#     s = Student('Krupa', 101, [80, 70, 90])
#     s.display()
#   Expected output:
#     Name: Krupa | Roll No: 101 | Percentage: 80.0%
# ======================================================================
def q15():
    class Student:
        def __init__(self, name, roll_no, marks):
            self.name = name
            self.roll_no = roll_no
            self.marks = marks                        # a list of 3 marks

        def percentage(self):
            return sum(self.marks) / len(self.marks)

        def display(self):
            print(f"Name: {self.name} | Roll No: {self.roll_no} | Percentage: {self.percentage()}%")

    s = Student("Krupa", 101, [80, 70, 90])
    s.display()


# ======================================================================
# Q16. Create a class Employee with a class variable emp_count. Every
#     time an object is created, the counter must increase. Create three
#     objects and display the total number of employees.
#
#   Sample input:
#     Employee('Amit')
#     Employee('Riya')
#     Employee('Karan')
#   Expected output:
#     Employee created: Amit
#     Employee created: Riya
#     Employee created: Karan
#     Total Employees: 3
# ======================================================================
def q16():
    class Employee:
        emp_count = 0                         # class variable: shared by all objects

        def __init__(self, name):
            self.name = name
            Employee.emp_count += 1           # add 1 every time an object is made
            print("Employee created:", name)

    Employee("Amit")
    Employee("Riya")
    Employee("Karan")
    print("Total Employees:", Employee.emp_count)


# ======================================================================
# Q17. Create a base class Person (name, age) and a derived class Teacher
#     that adds a subject attribute. Use super().__init__() in the
#     derived class and display all details.
#
#   Sample input:
#     t = Teacher('Krupa', 35, 'Python')
#     t.display()
#   Expected output:
#     Name: Krupa, Age: 35
#     Subject: Python
# ======================================================================
def q17():
    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age

    class Teacher(Person):
        def __init__(self, name, age, subject):
            super().__init__(name, age)       # the parent class sets name and age
            self.subject = subject

        def display(self):
            print(f"Name: {self.name}, Age: {self.age}")
            print("Subject:", self.subject)

    t = Teacher("Krupa", 35, "Python")
    t.display()


# ======================================================================
# Q18. Create a base class Shape with a method area(). Derive Circle
#     (radius, use 3.14) and Square (side) and override area() in both
#     classes. Display the area of each object.
#
#   Sample input:
#     Circle radius = 7
#     Square side = 4
#   Expected output:
#     Circle Area: 153.86
#     Square Area: 16
# ======================================================================
def q18():
    class Shape:
        def area(self):
            return 0

    class Circle(Shape):
        def __init__(self, radius):
            self.radius = radius

        def area(self):                       # overrides area() of Shape
            return round(3.14 * self.radius * self.radius, 2)

    class Square(Shape):
        def __init__(self, side):
            self.side = side

        def area(self):                       # overrides area() of Shape
            return self.side * self.side

    c = Circle(7)
    s = Square(4)
    print("Circle Area:", c.area())
    print("Square Area:", s.area())


# ======================================================================
# Q19. Write a menu-driven Python program that accepts a paragraph and
#     performs the operations below until the user selects Exit: 1.
#     Count total words 2. Find the longest word (first one in case of
#     tie) 3. Reverse every word of the text 4. Display all palindrome
#     words (ignore case) 5. Count how many times a given character
#     appears (ignore case) 6. Exit
#
#   Sample input:
#     Enter text: Madam Anna saw a level road
#     Choice: 1
#     Choice: 2
#     Choice: 3
#     Choice: 4
#     Choice: 5
#     Enter character: a
#     Choice: 6
#   Expected output:
#     Total words: 6
#     Longest word: Madam
#     madaM annA was a level daor
#     Palindromes: Madam, Anna, a, level
#     'a' appears 7 times
#     Exit
# ======================================================================
def q19():
    text = input("Enter text: ")
    words = text.split()

    while True:
        print("1. Count words  2. Longest word  3. Reverse every word")
        print("4. Palindrome words  5. Count a character  6. Exit")
        choice = input("Choice: ")

        if choice == "1":
            print("Total words:", len(words))

        elif choice == "2":
            longest = words[0]
            for w in words:
                if len(w) > len(longest):     # > (not >=) keeps the first word in a tie
                    longest = w
            print("Longest word:", longest)

        elif choice == "3":
            reversed_words = []
            for w in words:
                reversed_words.append(w[::-1])
            print(" ".join(reversed_words))

        elif choice == "4":
            palindromes = []
            for w in words:
                if w.lower() == w.lower()[::-1]:
                    palindromes.append(w)
            print("Palindromes:", ", ".join(palindromes))

        elif choice == "5":
            ch = input("Enter character: ").lower()
            print(f"'{ch}' appears {text.lower().count(ch)} times")

        elif choice == "6":
            print("Exit")
            break

        else:
            print("Invalid choice")


# ======================================================================
# Q20. A valid student ID has exactly 8 characters in the format
#     YYCCCNNN: first 2 characters digits, next 3 uppercase letters
#     (course), last 3 characters digits. Accept a list of IDs, validate
#     each and display the reason for failure. For valid IDs display the
#     admission year (20YY), course, roll number and generate the email
#     id as <id in lowercase>@charusat.edu.in.
#
#   Sample input:
#     IDs: 24BCA001 23BCA045 24bca001 24BCA0A1
#   Expected output:
#     24BCA001 -> Valid | Year: 2024 | Course: BCA | Roll: 001
#     Email: 24bca001@charusat.edu.in
#     23BCA045 -> Valid | Year: 2023 | Course: BCA | Roll: 045
#     Email: 23bca045@charusat.edu.in
#     24bca001 -> Invalid (course code must be uppercase letters)
#     24BCA0A1 -> Invalid (last 3 characters must be digits)
# ======================================================================
def q20():
    ids = input("IDs: ").split()

    for sid in ids:
        if len(sid) != 8:
            print(sid, "-> Invalid (must have exactly 8 characters)")
        elif not sid[:2].isdigit():
            print(sid, "-> Invalid (first 2 characters must be digits)")
        elif not (sid[2:5].isalpha() and sid[2:5].isupper()):
            print(sid, "-> Invalid (course code must be uppercase letters)")
        elif not sid[5:].isdigit():
            print(sid, "-> Invalid (last 3 characters must be digits)")
        else:
            year = "20" + sid[:2]
            course = sid[2:5]
            roll = sid[5:]
            print(sid, "-> Valid | Year:", year, "| Course:", course, "| Roll:", roll)
            print("Email:", sid.lower() + "@charusat.edu.in")


# ======================================================================
# Q21. Accept the number of students and, for each student, the name and
#     marks of 3 subjects. Store the data in lists. Display for every
#     student the total, percentage and grade (75 and above: A, 60-74:
#     B, 40-59: C, below 40: F). Finally display the topper, the class
#     average percentage and the number of failed students.
#
#   Sample input:
#     Students: 3
#     Krupa 80 70 90
#     Rohan 55 65 60
#     Meera 35 30 45
#   Expected output:
#     Krupa | Total: 240 | 80.0% | Grade: A
#     Rohan | Total: 180 | 60.0% | Grade: B
#     Meera | Total: 110 | 36.67% | Grade: F
#     Topper: Krupa
#     Class Average: 58.89%
#     Failed Students: 1
# ======================================================================
def q21():
    n = int(input("Students: "))

    names = []
    totals = []
    percentages = []
    grades = []

    for i in range(n):
        data = input("Name and 3 marks: ").split()      # like: Krupa 80 70 90
        total = int(data[1]) + int(data[2]) + int(data[3])
        percentage = round(total / 3, 2)
        if percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 40:
            grade = "C"
        else:
            grade = "F"
        names.append(data[0])
        totals.append(total)
        percentages.append(percentage)
        grades.append(grade)

    for i in range(n):
        print(f"{names[i]} | Total: {totals[i]} | {percentages[i]}% | Grade: {grades[i]}")

    best = 0                                  # position of the topper
    for i in range(n):
        if percentages[i] > percentages[best]:
            best = i

    print("Topper:", names[best])
    print(f"Class Average: {round(sum(percentages) / n, 2)}%")
    print("Failed Students:", grades.count("F"))


# ======================================================================
# Q22. Create a menu-driven shopping cart using two lists (items and
#     prices) with options: 1. Add item 2. Remove item by name 3. View
#     cart 4. Generate bill 5. Exit. In the bill, give a 10% discount if
#     the total exceeds 500.
#
#   Sample input:
#     Add: Pen 10
#     Add: Notebook 50
#     Add: Bag 800
#     Remove: Pen
#     View cart
#     Generate bill
#   Expected output:
#     Cart: Notebook - 50, Bag - 800
#     Total: 850
#     Discount (10%): 85.0
#     Payable Amount: 765.0
# ======================================================================
def q22():
    items = []
    prices = []

    while True:
        print("1. Add item  2. Remove item  3. View cart  4. Generate bill  5. Exit")
        choice = input("Choice: ")

        if choice == "1":
            item = input("Item name: ")
            price = int(input("Price: "))
            items.append(item)
            prices.append(price)
            print(item, "added.")

        elif choice == "2":
            item = input("Item name to remove: ")
            if item in items:
                i = items.index(item)         # find its position
                items.pop(i)                  # remove it from both lists at that position
                prices.pop(i)
                print(item, "removed.")
            else:
                print("Item not found.")

        elif choice == "3":
            cart = []
            for i in range(len(items)):
                cart.append(items[i] + " - " + str(prices[i]))
            print("Cart:", ", ".join(cart))

        elif choice == "4":
            total = sum(prices)
            discount = 0
            if total > 500:
                discount = total * 10 / 100
            print("Total:", total)
            print("Discount (10%):", discount)
            print("Payable Amount:", total - discount)

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice")


# ======================================================================
# Q23. Store books in a dictionary such as {101: {'title': 'Python
#     Basics', 'author': 'Krupa Pathak', 'available': True}, 102:
#     {...}}. Write a menu-driven program with options: 1. Display books
#     2. Issue book 3. Return book 4. Add new book 5. Exit. Show proper
#     messages for invalid ID, already issued book and returning a book
#     that was not issued.
#
#   Sample input:
#     Issue: 101
#     Issue: 101
#     Return: 101
#     Issue: 105
#   Expected output:
#     Book 'Python Basics' issued successfully.
#     Book already issued.
#     Book returned.
#     Invalid Book ID.
#
#   Note:
#     The run below also tries to return a book that was not issued,
#     adds a book and displays all books.
# ======================================================================
def q23():
    books = {
        101: {"title": "Python Basics", "author": "Krupa Pathak", "available": True},
        102: {"title": "Java Programming", "author": "James Gosling", "available": True},
    }

    while True:
        print("1. Display books  2. Issue book  3. Return book  4. Add new book  5. Exit")
        choice = input("Choice: ")

        if choice == "1":
            for book_id in books:
                book = books[book_id]
                if book["available"]:
                    status = "Available"
                else:
                    status = "Issued"
                print(book_id, "|", book["title"], "|", book["author"], "|", status)

        elif choice == "2":
            book_id = int(input("Book ID: "))
            if book_id not in books:
                print("Invalid Book ID.")
            elif books[book_id]["available"] == False:
                print("Book already issued.")
            else:
                books[book_id]["available"] = False
                title = books[book_id]["title"]
                print(f"Book '{title}' issued successfully.")

        elif choice == "3":
            book_id = int(input("Book ID: "))
            if book_id not in books:
                print("Invalid Book ID.")
            elif books[book_id]["available"] == True:
                print("This book was not issued.")
            else:
                books[book_id]["available"] = True
                print("Book returned.")

        elif choice == "4":
            book_id = int(input("New Book ID: "))
            if book_id in books:
                print("This Book ID already exists.")
            else:
                title = input("Title: ")
                author = input("Author: ")
                books[book_id] = {"title": title, "author": author, "available": True}
                print("Book added.")

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice")


# ======================================================================
# Q24. Create a class Account (acc_no, holder, balance) with deposit(),
#     withdraw() and __str__(). Create a derived class SavingsAccount
#     with interest_rate, add_interest(), and override withdraw() so
#     that the balance can never fall below the minimum balance of Rs.
#     1000.
#
#   Sample input:
#     acc = SavingsAccount(101, 'Krupa', 5000, 4)
#     acc.deposit(2000)
#     acc.withdraw(3000)
#     acc.withdraw(3500)
#     acc.add_interest()
#     print(acc)
#   Expected output:
#     Balance: 7000
#     Balance: 4000
#     Withdrawal denied: minimum balance of Rs. 1000 required
#     Interest added: 160.0
#     101 | Krupa | Balance: 4160.0
# ======================================================================
def q24():
    class Account:
        def __init__(self, acc_no, holder, balance):
            self.acc_no = acc_no
            self.holder = holder
            self.balance = balance

        def deposit(self, amount):
            self.balance += amount
            print("Balance:", self.balance)

        def withdraw(self, amount):
            if amount > self.balance:
                print("Insufficient balance")
            else:
                self.balance -= amount
                print("Balance:", self.balance)

        def __str__(self):
            return f"{self.acc_no} | {self.holder} | Balance: {self.balance}"

    class SavingsAccount(Account):
        def __init__(self, acc_no, holder, balance, interest_rate):
            super().__init__(acc_no, holder, balance)
            self.interest_rate = interest_rate

        def add_interest(self):
            interest = self.balance * self.interest_rate / 100
            self.balance += interest
            print("Interest added:", interest)

        def withdraw(self, amount):                   # overrides withdraw() of Account
            if self.balance - amount < 1000:
                print("Withdrawal denied: minimum balance of Rs. 1000 required")
            else:
                super().withdraw(amount)              # use the parent's withdraw()

    acc = SavingsAccount(101, "Krupa", 5000, 4)
    acc.deposit(2000)
    acc.withdraw(3000)
    acc.withdraw(3500)
    acc.add_interest()
    print(acc)


# ======================================================================
# Q25. Create a base class Employee (name, base_salary) with method
#     calculate_salary(). Create derived classes Manager (base + 20%
#     bonus), Developer (base + 10% bonus) and Intern (fixed stipend of
#     15000). Store objects of all types in one list and use a loop to
#     display every salary and the total payroll.
#
#   Sample input:
#     Manager('Amit', 50000)
#     Developer('Riya', 50000)
#     Intern('Karan')
#   Expected output:
#     Amit (Manager) Salary = 60000
#     Riya (Developer) Salary = 55000
#     Karan (Intern) Salary = 15000
#     Total Payroll = 130000
# ======================================================================
def q25():
    class Employee:
        def __init__(self, name, base_salary=0):
            self.name = name
            self.base_salary = base_salary

        def calculate_salary(self):
            return self.base_salary

    class Manager(Employee):
        def calculate_salary(self):
            return self.base_salary + self.base_salary * 20 // 100    # base + 20% bonus

    class Developer(Employee):
        def calculate_salary(self):
            return self.base_salary + self.base_salary * 10 // 100    # base + 10% bonus

    class Intern(Employee):
        def calculate_salary(self):
            return 15000                                             # fixed stipend

    employees = [Manager("Amit", 50000), Developer("Riya", 50000), Intern("Karan")]

    total = 0
    for e in employees:
        salary = e.calculate_salary()         # each class runs its own version (polymorphism)
        print(f"{e.name} ({type(e).__name__}) Salary = {salary}")
        total += salary

    print("Total Payroll =", total)


# ======================================================================
# Q26. Create an abstract class Shape (using the abc module) with
#     abstract methods area() and perimeter(). Implement the concrete
#     classes Circle (radius, pi = 3.14159), Rectangle (length, breadth)
#     and Triangle (three sides, Heron's formula). Store the objects in
#     a list, display area and perimeter (2 decimal places) and find the
#     shape with the largest area.
#
#   Sample input:
#     Circle(3)
#     Rectangle(4, 5)
#     Triangle(3, 4, 5)
#   Expected output:
#     Circle    -> Area: 28.27, Perimeter: 18.85
#     Rectangle -> Area: 20.00, Perimeter: 18.00
#     Triangle  -> Area: 6.00, Perimeter: 12.00
#     Largest Area: Rectangle
#
#   Note:
#     The question bank's sample says "Largest Area: Rectangle", but
#     that is a mistake in the bank. The circle's area (28.27) is
#     bigger than the rectangle's (20.00), so the correct output is
#     "Largest Area: Circle".
# ======================================================================
def q26():
    class Shape(ABC):
        @abstractmethod
        def area(self):
            pass

        @abstractmethod
        def perimeter(self):
            pass

    class Circle(Shape):
        def __init__(self, radius):
            self.radius = radius

        def area(self):
            return 3.14159 * self.radius * self.radius

        def perimeter(self):
            return 2 * 3.14159 * self.radius

    class Rectangle(Shape):
        def __init__(self, length, breadth):
            self.length = length
            self.breadth = breadth

        def area(self):
            return self.length * self.breadth

        def perimeter(self):
            return 2 * (self.length + self.breadth)

    class Triangle(Shape):
        def __init__(self, a, b, c):
            self.a = a
            self.b = b
            self.c = c

        def perimeter(self):
            return self.a + self.b + self.c

        def area(self):                                   # Heron's formula
            s = self.perimeter() / 2
            return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5

    shapes = [Circle(3), Rectangle(4, 5), Triangle(3, 4, 5)]

    largest = shapes[0]
    for shape in shapes:
        name = type(shape).__name__
        # :<9 makes the name 9 characters wide, :.2f shows 2 decimal places
        print(f"{name:<9} -> Area: {shape.area():.2f}, Perimeter: {shape.perimeter():.2f}")
        if shape.area() > largest.area():
            largest = shape

    print("Largest Area:", type(largest).__name__)


# ======================================================================
# Q27. Create a base class Room (room_no, guest_name, price_per_night)
#     with calculate_bill(nights). Derive StandardRoom (nights x price),
#     DeluxeRoom (nights x (price + Rs. 300 breakfast)) and SuiteRoom
#     (nights x price + Rs. 1000 butler service). Override
#     calculate_bill() in each class and display the bill for a list of
#     bookings.
#
#   Sample input:
#     StandardRoom(1, 'Karan', 1500) - 2 nights
#     DeluxeRoom(2, 'Rohan', 2500) - 3 nights
#     SuiteRoom(3, 'Meera', 5000) - 2 nights
#   Expected output:
#     Karan (Standard, 2 nights) -> Bill: Rs. 3000
#     Rohan (Deluxe, 3 nights) -> Bill: Rs. 8400
#     Meera (Suite, 2 nights) -> Bill: Rs. 11000
# ======================================================================
def q27():
    class Room:
        room_type = "Room"

        def __init__(self, room_no, guest_name, price_per_night):
            self.room_no = room_no
            self.guest_name = guest_name
            self.price_per_night = price_per_night

        def calculate_bill(self, nights):
            return nights * self.price_per_night

    class StandardRoom(Room):
        room_type = "Standard"

        def calculate_bill(self, nights):
            return nights * self.price_per_night

    class DeluxeRoom(Room):
        room_type = "Deluxe"

        def calculate_bill(self, nights):
            return nights * (self.price_per_night + 300)      # Rs. 300 breakfast every night

    class SuiteRoom(Room):
        room_type = "Suite"

        def calculate_bill(self, nights):
            return nights * self.price_per_night + 1000      # Rs. 1000 butler service

    bookings = [(StandardRoom(1, "Karan", 1500), 2),
                (DeluxeRoom(2, "Rohan", 2500), 3),
                (SuiteRoom(3, "Meera", 5000), 2)]

    for room, nights in bookings:
        bill = room.calculate_bill(nights)
        print(f"{room.guest_name} ({room.room_type}, {nights} nights) -> Bill: Rs. {bill}")


# ======================================================================
# Q28. Create a class Product (name, price) and a class Cart that stores
#     product objects with quantity. Cart must have add_product(product,
#     qty), remove_product(name), total() and apply_coupon(code). The
#     coupon SAVE10 gives 10% off; any other code is invalid. Display
#     the cart summary and the final amount.
#
#   Sample input:
#     cart.add_product(Product('Laptop', 50000), 1)
#     cart.add_product(Product('Mouse', 500), 2)
#     cart.total()
#     cart.apply_coupon('SAVE10')
#     cart.apply_coupon('HELLO')
#   Expected output:
#     Laptop x 1 = 50000
#     Mouse x 2 = 1000
#     Total: 51000
#     Coupon applied. Final Amount: 45900.0
#     Invalid coupon code.
#
#   Note:
#     The last two lines of the code are extra. They show
#     remove_product().
# ======================================================================
def q28():
    class Product:
        def __init__(self, name, price):
            self.name = name
            self.price = price

    class Cart:
        def __init__(self):
            self.items = []                       # each item is [product, qty]

        def add_product(self, product, qty):
            self.items.append([product, qty])

        def remove_product(self, name):
            for item in self.items:
                if item[0].name == name:
                    self.items.remove(item)
                    print(name, "removed from the cart.")
                    return
            print(name, "is not in the cart.")

        def get_total(self):                      # adds up the cart, prints nothing
            amount = 0
            for item in self.items:
                amount += item[0].price * item[1]
            return amount

        def total(self):                          # prints the cart summary
            for item in self.items:
                print(item[0].name, "x", item[1], "=", item[0].price * item[1])
            print("Total:", self.get_total())

        def apply_coupon(self, code):
            if code == "SAVE10":
                amount = self.get_total()
                final = amount - amount * 10 / 100
                print("Coupon applied. Final Amount:", final)
            else:
                print("Invalid coupon code.")

    cart = Cart()
    cart.add_product(Product("Laptop", 50000), 1)
    cart.add_product(Product("Mouse", 500), 2)
    cart.total()
    cart.apply_coupon("SAVE10")
    cart.apply_coupon("HELLO")

    cart.remove_product("Mouse")                  # extra: shows remove_product()
    cart.total()


# ======================================================================
# Q29. Write a Python program to accept a number and check whether it is
#     Prime or Not Prime using a for loop and the break statement.
#
#   Sample input:
#     Enter number: 29
#
#     Enter number: 15
#   Expected output:
#     29 is a Prime Number
#
#     15 is Not a Prime Number
# ======================================================================
def q29():
    for run in range(2):                  # checks 2 numbers, like the sample (one is enough in the exam)
        n = int(input("Enter number: "))

        prime = True
        if n < 2:
            prime = False
        for i in range(2, n):
            if n % i == 0:                # found a factor, so it is not prime
                prime = False
                break                     # no need to check more

        if prime:
            print(n, "is a Prime Number")
        else:
            print(n, "is Not a Prime Number")


# ======================================================================
# Q30. Write a Python program to accept a sentence from the user and
#     display the number of words, the total characters including
#     spaces, and the total characters excluding spaces.
#
#   Sample input:
#     Enter sentence: Python is fun
#   Expected output:
#     Words: 3
#     Characters (with spaces): 13
#     Characters (without spaces): 11
#
#   Note:
#     This is the same question as Q1. This answer counts the spaces
#     with a loop instead.
# ======================================================================
def q30():
    sentence = input("Enter sentence: ")

    spaces = 0
    for ch in sentence:                   # count the spaces with a loop
        if ch == " ":
            spaces += 1

    print("Words:", len(sentence.split()))
    print("Characters (with spaces):", len(sentence))
    print("Characters (without spaces):", len(sentence) - spaces)


# ======================================================================
# Q31. Write a Python program to accept a list of integers and separate
#     them into two new lists: Even numbers and Odd numbers. Also
#     display the sum of each list.
#
#   Sample input:
#     Input List: [12, 7, 15, 20, 9, 14]
#   Expected output:
#     Even Numbers List: [12, 20, 14]  Sum = 46
#     Odd Numbers List: [7, 15, 9]  Sum = 31
# ======================================================================
def q31():
    numbers = list(map(int, input("Input List: ").split()))

    even = []
    odd = []
    for n in numbers:
        if n % 2 == 0:
            even.append(n)
        else:
            odd.append(n)

    print("Even Numbers List:", even, " Sum =", sum(even))
    print("Odd Numbers List:", odd, " Sum =", sum(odd))


# ======================================================================
# Q32. Write a Python program to remove all duplicate elements from a
#     list while maintaining the original order. Display the number of
#     duplicates removed.
#
#   Sample input:
#     Input List: [10, 20, 10, 30, 20, 40]
#   Expected output:
#     List after removing duplicates: [10, 20, 30, 40]
#     Duplicates removed: 2
# ======================================================================
def q32():
    numbers = list(map(int, input("Input List: ").split()))

    unique = []
    for n in numbers:
        if n not in unique:
            unique.append(n)

    print("List after removing duplicates:", unique)
    print("Duplicates removed:", len(numbers) - len(unique))


# ======================================================================
# Q33. Store the monthly electricity bills of six months in a dictionary.
#     Display the month with the highest bill, the month with the lowest
#     bill, the total and the average bill.
#
#   Sample input:
#     January: 2200
#     February: 1850
#     March: 2400
#     April: 1990
#     May: 2100
#     June: 1950
#   Expected output:
#     Highest Bill: March - Rs. 2400
#     Lowest Bill: February - Rs. 1850
#     Total: 12490
#     Average: 2081.67
# ======================================================================
def q33():
    months = ["January", "February", "March", "April", "May", "June"]

    bills = {}
    for month in months:
        bills[month] = int(input(month + ": "))

    highest = max(bills, key=bills.get)       # the month with the biggest bill
    lowest = min(bills, key=bills.get)        # the month with the smallest bill
    total = sum(bills.values())

    print("Highest Bill:", highest, "- Rs.", bills[highest])
    print("Lowest Bill:", lowest, "- Rs.", bills[lowest])
    print("Total:", total)
    print("Average:", round(total / len(bills), 2))


# ======================================================================
# Q34. Accept n students (ID and name) and store them in a dictionary.
#     Then accept an ID to search and display the name, or "Student not
#     found" if the ID does not exist.
#
#   Sample input:
#     n = 3
#     101 Krupa
#     102 Rohan
#     103 Meera
#     Search ID: 102
#     Search ID: 110
#   Expected output:
#     Name: Rohan
#     Student not found
# ======================================================================
def q34():
    n = int(input("n = "))

    students = {}
    for i in range(n):
        student_id = input("ID: ")
        name = input("Name: ")
        students[student_id] = name

    for run in range(2):                  # 2 searches, like the sample (one is enough in the exam)
        search = input("Search ID: ")
        if search in students:
            print("Name:", students[search])
        else:
            print("Student not found")


# ======================================================================
# Q35. Create a dictionary with student ids as keys and a list of 5
#     subject marks (out of 100) as values. Calculate the percentage of
#     each student and store it in a new dictionary.
#
#   Sample input:
#     {'23BCA001': [43, 45, 67, 78, 89], '23BCA002': [80, 70, 90, 60, 75]}
#   Expected output:
#     {'23BCA001': 64.4, '23BCA002': 75.0}
# ======================================================================
def q35():
    marks = {"23BCA001": [43, 45, 67, 78, 89],
             "23BCA002": [80, 70, 90, 60, 75]}

    percentages = {}
    for student_id in marks:
        percentages[student_id] = sum(marks[student_id]) / len(marks[student_id])

    print(percentages)


# ======================================================================
# Q36. Write a Python program to count the frequency of each character of
#     a string using a dictionary.
#
#   Sample input:
#     Enter a string: python programming
#   Expected output:
#     {'p': 2, 'y': 1, 't': 1, 'h': 1, 'o': 2, 'n': 2, ' ': 1, 'r': 2, 'g': 2, 'a': 1, 'm': 2, 'i': 1}
# ======================================================================
def q36():
    text = input("Enter a string: ")

    count = {}
    for ch in text:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1

    print(count)


# ======================================================================
# Q37. Create an abstract class Notification with the abstract method
#     send_message(user, text). Implement EmailNotification and
#     SMSNotification. Show that Notification itself cannot be
#     instantiated.
#
#   Sample input:
#     EmailNotification().send_message('krupa@charusat.edu.in', 'College will remain closed tomorrow.')
#     SMSNotification().send_message('9876543210', 'College will remain closed tomorrow.')
#   Expected output:
#     Sending Email to krupa@charusat.edu.in: College will remain closed tomorrow.
#     Sending SMS to 9876543210: College will remain closed tomorrow.
# ======================================================================
def q37():
    class Notification(ABC):
        @abstractmethod
        def send_message(self, user, text):
            pass

    class EmailNotification(Notification):
        def send_message(self, user, text):
            print(f"Sending Email to {user}: {text}")

    class SMSNotification(Notification):
        def send_message(self, user, text):
            print(f"Sending SMS to {user}: {text}")

    EmailNotification().send_message("krupa@charusat.edu.in", "College will remain closed tomorrow.")
    SMSNotification().send_message("9876543210", "College will remain closed tomorrow.")

    # Notification itself cannot be made, because send_message() has no code in it.
    # try / except catches the error, so we can print it instead of stopping the program.
    try:
        Notification()
    except TypeError as error:
        print("Error:", error)


# ======================================================================
# Q38. Create a base class Ride (ride_id, passenger_name, distance_km,
#     base_fare) with calculate_fare(). Derive EconomyRide (base + Rs.
#     10/km), PremiumRide (base + Rs. 18/km + Rs. 50 Wi-Fi charge) and
#     OutstationRide (base + Rs. 15/km + Rs. 300 driver allowance).
#     Override calculate_fare() in each class, book rides from a list
#     and display every fare and the total collection. (Take base fare =
#     0 in the sample.)
#
#   Sample input:
#     EconomyRide(1, 'Karan', 15)
#     PremiumRide(2, 'Rohan', 15)
#     OutstationRide(3, 'Meera', 100)
#   Expected output:
#     Booking Economy for Karan (15 km) -> Fare: Rs. 150
#     Booking Premium for Rohan (15 km) -> Fare: Rs. 320
#     Booking Outstation for Meera (100 km) -> Fare: Rs. 1800
#     Total Collection: Rs. 2270
# ======================================================================
def q38():
    class Ride:
        ride_type = "Ride"

        def __init__(self, ride_id, passenger_name, distance_km, base_fare=0):
            self.ride_id = ride_id
            self.passenger_name = passenger_name
            self.distance_km = distance_km
            self.base_fare = base_fare

        def calculate_fare(self):
            return self.base_fare

    class EconomyRide(Ride):
        ride_type = "Economy"

        def calculate_fare(self):
            return self.base_fare + 10 * self.distance_km

    class PremiumRide(Ride):
        ride_type = "Premium"

        def calculate_fare(self):
            return self.base_fare + 18 * self.distance_km + 50      # Rs. 50 Wi-Fi charge

    class OutstationRide(Ride):
        ride_type = "Outstation"

        def calculate_fare(self):
            return self.base_fare + 15 * self.distance_km + 300     # Rs. 300 driver allowance

    rides = [EconomyRide(1, "Karan", 15),
             PremiumRide(2, "Rohan", 15),
             OutstationRide(3, "Meera", 100)]

    total = 0
    for ride in rides:
        fare = ride.calculate_fare()
        print(f"Booking {ride.ride_type} for {ride.passenger_name} ({ride.distance_km} km) -> Fare: Rs. {fare}")
        total += fare

    print("Total Collection: Rs.", total)


# ======================================================================
# Q39. Using the class MovieTicket (movie_name, seat_no, price) and a
#     list of ticket objects, write a menu-driven program: 1. Book
#     ticket 2. Cancel ticket by seat no 3. Display all tickets 4. Total
#     collection 5. Check affordability for a budget 6. Exit. Do not
#     allow a seat to be booked twice.
#
#   Sample input:
#     Book: Avengers A12 250
#     Book: Avengers A13 250
#     Book: Avengers A12 250
#     Cancel: A12
#     Display all
#     Total collection
#     Budget: 300 for seat A13
#   Expected output:
#     Ticket booked: Avengers | Seat A12 | Rs. 250
#     Ticket booked: Avengers | Seat A13 | Rs. 250
#     Seat A12 is already booked.
#     Ticket A12 cancelled.
#     Avengers | Seat A13 | Rs. 250
#     Total Collection: Rs. 250
#     Affordable within budget Rs. 300
# ======================================================================
def q39():
    class MovieTicket:
        def __init__(self, movie_name, seat_no, price):
            self.movie_name = movie_name
            self.seat_no = seat_no
            self.price = price

        def is_affordable(self, budget):
            return self.price <= budget

        def __str__(self):
            return f"{self.movie_name} | Seat {self.seat_no} | Rs. {self.price}"

    tickets = []

    while True:
        print("1. Book ticket  2. Cancel ticket  3. Display all  4. Total collection")
        print("5. Check affordability  6. Exit")
        choice = input("Choice: ")

        if choice == "1":
            movie = input("Movie: ")
            seat = input("Seat: ")
            price = int(input("Price: "))
            booked = False
            for t in tickets:
                if t.seat_no == seat:
                    booked = True
            if booked:
                print("Seat", seat, "is already booked.")
            else:
                ticket = MovieTicket(movie, seat, price)
                tickets.append(ticket)
                print("Ticket booked:", ticket)

        elif choice == "2":
            seat = input("Seat to cancel: ")
            found = None
            for t in tickets:
                if t.seat_no == seat:
                    found = t
            if found is None:
                print("Seat", seat, "is not booked.")
            else:
                tickets.remove(found)
                print("Ticket", seat, "cancelled.")

        elif choice == "3":
            for t in tickets:
                print(t)

        elif choice == "4":
            total = 0
            for t in tickets:
                total += t.price
            print("Total Collection: Rs.", total)

        elif choice == "5":
            seat = input("Seat: ")
            budget = int(input("Budget: "))
            found = None
            for t in tickets:
                if t.seat_no == seat:
                    found = t
            if found is None:
                print("Seat", seat, "is not booked.")
            elif found.is_affordable(budget):
                print("Affordable within budget Rs.", budget)
            else:
                print("Not affordable within budget Rs.", budget)

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice")

# ======================================================================
# MENU: run any question by its number
# ======================================================================

# A list of the 39 functions. questions[0] is q1, questions[1] is q2, and so on.
questions = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16,
             q17, q18, q19, q20, q21, q22, q23, q24, q25, q26, q27, q28, q29, q30,
             q31, q32, q33, q34, q35, q36, q37, q38, q39]


def main():
    while True:
        print()
        choice = input("Question number (1-39), or 0 to stop: ").strip()
        if choice == "0":
            print("Thank you!")
            break
        elif choice.isdigit() and 1 <= int(choice) <= 39:
            print("----- Question", choice, "-----")
            questions[int(choice) - 1]()      # run that question's function
        else:
            print("Type a number from 1 to 39, or 0 to stop.")


main()
