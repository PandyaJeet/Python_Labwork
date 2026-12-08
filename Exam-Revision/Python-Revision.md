# Python Programming (CAUE302): Exam Revision

**24BCA095** · Built from your `Python_Labwork` folder: class manuals Week 1–7, Assignments 1–3, the 39-question practice bank (Assignment-4) and your own `.py` files.

Read sections 0–12 first. Then solve section 13 without looking back.

## 0. What can come in the exam

| Topic | Class manual | Questions in your folder |
|---|---|---|
| Basics, types, operators, I/O | Week 1, Week 2 | Assignment-1 Q1–14 |
| if and loops | Week 3 | Assignment-1 Q15–28 · Bank Q29 |
| Strings | Week 4 | Assignment-2 Q1, 2, 6, 10, 11, 14 · Bank Q1–4, 19, 20, 30 |
| Lists, tuples | Week 4 | Assignment-2 Q3–5, 7–9, 12, 13, 15, 16 · Bank Q5–8, 21, 22, 31, 32 |
| Dictionaries, sets | Week 5 | Assignment-2 Q17–24 · Bank Q9–14, 23, 33–36 |
| Functions | Week 6–7 | Assignment-2 Q25–32 |
| OOP | Assignment-3 | Assignment-3 Q1–11 · Bank Q15–18, 24–28, 37–39 |

Bank = `Assignment-4.pdf` = `CAUE302_Internal_Practical_Practice_Questions.pdf` (the same file). Model answers for it are in `InternalPractice\test.pdf`.

## 1. Python basics and Jupyter (Week 1)

| Point | Answer |
|---|---|
| Python is | high-level, interpreted, object-oriented, general-purpose |
| Made by | Guido van Rossum, 1991 |
| Features | easy to learn, simple syntax, platform independent, open source, interpreted, large standard library |
| Used in | web, data science, AI, ML, automation, science |
| Class version | Python 3.12.10 (everyone on the same version) |
| `python` not found in CMD | Python is installed but not in PATH. Find it with `where python`, then add the `Python312` and `Python312\Scripts` folders to PATH |
| `.ipynb` | Interactive Python Notebook: code in cells, output under each cell |
| Kernel | the engine that runs the code. Pick "Python 3.12.x" at the top right |
| `print()` | a built-in function that shows output |

| Jupyter key | Does |
|---|---|
| Shift + Enter | run the cell (the most used one) |
| Alt + Enter | run the cell and add a new one |
| A / B | new cell above / below (press Esc first) |
| D D | delete the cell (press Esc first) |
| Ctrl + S | save |

**Traps**

- `#` starts a comment. A `''' ... '''` block is a string, not a comment. Code inside it never runs.
- Python is case-sensitive: `Print("hi")` gives NameError.
- Indentation is part of the code. Wrong spaces give IndentationError.
- Naming a variable `str`, `sum`, `list` or `dict` hides the built-in. Later `str(5)` gives TypeError: 'str' object is not callable.

## 2. Variables, data types, input and output (Week 2)

**Dynamic typing:** Python decides the type at run time from the value. One name can hold an int, then a str.

```python
a = 10          # <class 'int'>
a = "Hello"     # now <class 'str'>
print(type(a))
```

| Static typing (C, Java) | Dynamic typing (Python) |
|---|---|
| type must be written | type is found by itself |
| checked at compile time | found while running |
| less flexible | more flexible |

**Variable names:** letters, digits and `_` only. Cannot start with a digit (`1name`), no hyphen (`student-name`), not a keyword (`class`). Python 3.12 has 35 keywords. `name` and `Name` are two different variables.

```python
a, b, c = 10, 20, 30     # many values at once
a = b = c = 100          # same value to all
a, b = b, a              # swap without a third variable
```

| Group | Types | Example |
|---|---|---|
| Numeric | `int`, `float`, `complex` | `10`, `25000.5`, `3+4j` |
| Sequence | `str`, `list`, `tuple`, `range` | `"Krupa"`, `[1, 2]`, `(1, 2)`, `range(1, 6)` |
| Mapping | `dict` | `{"name": "Krupa"}` |
| Set | `set`, `frozenset` | `{10, 20}`, `frozenset([10, 20])` |
| Boolean | `bool` | `True`, `False` |
| Binary | `bytes`, `bytearray`, `memoryview` | `b"Python"`, `bytearray(5)` |
| None | `NoneType` | `None` |

Can change (mutable): `list`, `dict`, `set`, `bytearray`. Cannot change (immutable): `int`, `float`, `complex`, `bool`, `str`, `tuple`, `frozenset`, `bytes`.

**Output and input**

```python
print("Python", "Java", "C", sep="-")        # Python-Java-C
print("Hello", end=" ")
print("Students")                            # Hello Students (same line)
name = input("Enter name: ")                 # input() always gives a str
age = int(input("Enter age: "))              # convert it
a, b = map(int, input().split())             # 2 numbers on one line
nums = list(map(int, input().split()))       # a list of numbers
print(f"{name} scored {75.456:.2f}")         # ... scored 75.46
```

| Code | Result |
|---|---|
| `"10" + "20"` | `"1020"` (joins text; convert first) |
| `"Age: " + 20` | TypeError: can only concatenate str (not "int") to str |
| `int("12.5")` | ValueError. `int(float("12.5"))` gives 12 |
| `int(12.9)`, `int(-7.9)` | 12, -7 (drops the decimal part) |
| `round(2.5)`, `round(3.5)` | 2, 4 (a .5 goes to the even number) |
| `round(2.675, 2)` | 2.67 (floats are stored a tiny bit off) |
| `round(66.0, 2)` vs `f"{66:.2f}"` | `66.0` vs `66.00` |
| `0.1 + 0.2 == 0.3` | False |
| `True + True` | 2 (bool is a kind of int) |
| `(3+4j).real`, `(3+4j).imag`, `abs(3+4j)` | 3.0, 4.0, 5.0 |
| `t = 5,` | a tuple `(5,)` |
| `x = {}` | an empty **dict**. An empty set is `set()` |
| `bool("False")`, `bool("")`, `bool([])` | True, False, False |

## 3. Operators (Week 2)

| Kind | Operators | Example → result |
|---|---|---|
| Arithmetic | `+ - * / % // **` | `20/3` → 6.666…, `20//3` → 6, `20%3` → 2, `2**3` → 8 |
| Assignment | `= += -= *= /= %= //= **=` | `a = 17; a %= 5` → 2 |
| Comparison | `== != > < >= <=` | always True or False. `1 < x < 10` works |
| Logical | `and or not` | and: both True · or: at least one · not: flips it |
| Bitwise | `& \| ^ ~ << >>` | `5&3` → 1, `5\|3` → 7, `5^3` → 6, `~5` → -6, `5<<1` → 10, `5>>1` → 2 |
| Membership | `in`, `not in` | `"P" in "Python"` → True |
| Identity | `is`, `is not` | True when both names point to the same object |

Bitwise works on binary: 5 = `101`, 3 = `011`. AND gives `001` = 1, OR gives `111` = 7, XOR gives `110` = 6. `n & 1` is 1 for odd numbers and 0 for even ones.

| Code | Result |
|---|---|
| `10 / 5` | 2.0 (`/` always gives a float) |
| `-7 // 2` | -4 (`//` rounds down) |
| `-7 % 3` | 2 (the sign follows the right number) |
| `2 ** 3 ** 2` | 512 (`**` works right to left) |
| `-2 ** 2` | -4 (`**` comes before the minus) |
| `a = 10; a /= 2` | 5.0 (now a float) |
| `0 or 5`, `3 and 4` | 5, 4 (they give back one of the values) |
| `[1, 2] == [1, 2]`, `[1, 2] is [1, 2]` | True, False |
| `a = 10; b = 10; a is b` | True (Python reuses small ints from -5 to 256) |
| `x++` | SyntaxError. Python has no `++`. Write `x += 1` |
| `"Krupa" in d` (d is a dict) | checks the keys only |

Order, high to low: `**` → `-x` → `* / // %` → `+ -` → `<< >>` → `&` → `^` → `|` → comparisons, `in`, `is` → `not` → `and` → `or`.

## 4. Decisions and loops (Week 3)

- A `:` opens a block. The block is the lines indented under it.
- `if / elif / else`: Python checks from the top. Only the first True branch runs. Put the highest limit first (`>= 75` before `>= 60`).
- Nested if: an `if` inside another `if` (loan question: check age, then salary).
- `while`: repeats while the condition is True. Change the variable inside, or it never stops.
- `for`: walks over a string, list, tuple, dict, set or `range`.

| `range` call | Gives |
|---|---|
| `range(5)` | 0 1 2 3 4 |
| `range(1, 6)` | 1 2 3 4 5 |
| `range(2, 21, 2)` | 2 4 6 … 20 |
| `range(10, 0, -3)` | 10 7 4 1 |
| `range(1, 13, 3)` | 1 4 7 10 |

| Word | Does |
|---|---|
| `break` | leaves the loop now |
| `continue` | skips the rest of this round and starts the next one |
| `pass` | does nothing (a placeholder) |
| loop `else` | runs only when the loop ended without `break` |

```python
n = int(input("Enter number: "))
for i in range(2, n):
    if n % i == 0:
        print(n, "is Not a Prime Number")
        break
else:                         # runs only if no break happened
    print(n, "is a Prime Number")
# trap: for n = 0 or 1 the loop is empty, so else runs. Check n < 2 first.
```

| Pattern | Key line |
|---|---|
| Sum of digits | `s += n % 10` then `n //= 10` |
| Reverse a number | `rev = rev * 10 + n % 10` |
| Factorial | `f = 1`, then `f *= i` for i in `range(1, n + 1)` |
| Fibonacci | `a, b = 0, 1`, then `a, b = b, a + b` |
| Factors | `if n % i == 0` for i in `range(1, n + 1)` |
| Leap year | `(y % 4 == 0 and y % 100 != 0) or y % 400 == 0` |
| Table of n | `print(n, "x", i, "=", n * i)` for i in `range(1, 11)` |
| Largest of 3 | `if a >= b and a >= c` … `elif b >= c` … `else` |

**Traps**

- After `for i in range(3): pass`, `i` is still 2.
- Removing items from a list while looping over it skips items. Loop over a copy: `for x in nums[:]`.
- A menu with `int(input())` crashes on a letter (ValueError). Compare text instead: `if choice == "1":`.

## 5. Strings (Week 4)

The index from the left starts at 0. From the right it starts at -1. A slice is `s[start:stop:step]`, and `stop` is not included.

| `s = "PYTHON"` | Result |
|---|---|
| `s[0]`, `s[-1]` | `P`, `N` |
| `s[1:4]` | `YTH` |
| `s[:2]`, `s[-3:]` | `PY`, `HON` |
| `s[::2]` | `PTO` |
| `s[::-1]` | `NOHTYP` (reverse) |
| `s[2:100]` | `THON` (a slice never gives an error) |
| `s[10]` | IndexError: string index out of range |
| `s[0] = "J"` | TypeError: 'str' object does not support item assignment |

A string never changes. Every method gives back a **new** string. `s.upper()` alone does nothing to `s`. Write `s = s.upper()`.

| Method | Before → after |
|---|---|
| `upper()`, `lower()` | `"Hi"` → `"HI"`, `"hi"` |
| `title()` | `"python programming"` → `"Python Programming"` |
| `capitalize()` | `"hello WORLD"` → `"Hello world"` |
| `swapcase()` | `"Hello"` → `"hELLO"` |
| `strip()`, `lstrip()`, `rstrip()` | `"  hi  "` → `"hi"` (both sides, left, right) |
| `replace("the", "a")` | `"the cat and the hat"` → `"a cat and a hat"` |
| `split()` | `"a  b c"` → `['a', 'b', 'c']` (any run of spaces) |
| `split(" ")` | `"a  b"` → `['a', '', 'b']` (every single space) |
| `" ".join(words)` | `['a', 'b']` → `"a b"` (items must be str) |
| `find(x)` / `index(x)` | first position. If missing: -1 / ValueError |
| `count(x)` | how many times (`"aaa".count("aa")` → 1, no overlap) |
| `startswith(x)`, `endswith(x)` | True or False |
| `isalpha()`, `isdigit()`, `isalnum()` | only letters / only digits / only letters or digits |
| `isspace()`, `isupper()`, `islower()` | only spaces / all letters upper / all letters lower |

| Check | Result |
|---|---|
| `"Hello World".isalpha()` | False (the space is not a letter) |
| `"12.5".isdigit()`, `"-5".isdigit()`, `"".isdigit()` | all False |
| `"BC1".isupper()` | True (digits are ignored). Add `isalpha()` to be sure |
| `"don't".title()` | `"Don'T"` |
| `"a" * 3` | `"aaa"` |
| `"Z" < "a"` | True (capital letters sort first) |

```python
clean = text.replace(" ", "").lower()       # palindrome, ignore case and spaces
print(clean == clean[::-1])

for ch in text:                              # count kinds of characters
    if ch.lower() in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
```

## 6. Lists and tuples (Week 4)

**List** `[ ]`: ordered, can change, allows duplicates and mixed types.

| Method | What it does |
|---|---|
| `append(x)` | adds one item at the end: `['apple', 'banana']` → `['apple', 'banana', 'cherry']` |
| `extend(list)` | adds each item: `[1]` → `[1, 2, 3]` |
| `insert(i, x)` | `insert(1, 'mango')` puts it at index 1 |
| `remove(x)` | deletes the first `x`. ValueError if missing |
| `pop()`, `pop(i)` | removes and **returns** the last item / item `i` |
| `del l[i]` | deletes item `i` (a statement, returns nothing) |
| `clear()` | makes it `[]` |
| `index(x)`, `count(x)` | first position / how many |
| `sort()`, `sort(reverse=True)` | sorts the list itself and returns None |
| `sorted(l)` | a new sorted list. `l` stays the same |
| `reverse()` | flips the order in place |
| `copy()` | a new list with the same items |
| `len`, `sum`, `min`, `max` | count, total, smallest, largest |

| Code | Result |
|---|---|
| `l = l.sort()` | `l` becomes None |
| `l.append([2, 3])` | adds one item, a list inside: `[1, [2, 3]]` |
| `b = a` then `b.append(3)` | `a` changes too (it is the same list). Use `b = a.copy()` |
| `list(set(l))` | removes duplicates but **loses the order** |
| `max(words, key=len)` | the first longest word |
| `[0] * 3`, `[1, 2] + [3]` | `[0, 0, 0]`, `[1, 2, 3]` |
| `sum([])`, `max([])` | 0, ValueError |

```python
unique = []                       # remove duplicates, keep the order
for x in nums:
    if x not in unique:
        unique.append(x)

first = second = None             # largest and second largest without sort()
for x in unique:
    if first is None or x > first:
        second, first = first, x
    elif second is None or x > second:
        second = x
```

**Tuple** `( )`: ordered, cannot change. Only two methods: `count()` and `index()`.

| Code | Result |
|---|---|
| `t = (5)` / `t = (5,)` | an int / a tuple |
| `roll, name, course = (101, "Krupa", "BCA")` | unpacking: one variable per item |
| `a, b = (1, 2, 3)` | ValueError: too many values to unpack (expected 2) |
| `first, *rest = (1, 2, 3)` | `1` and `[2, 3]` |
| `t[0] = 9` | TypeError: 'tuple' object does not support item assignment |
| change a tuple | `l = list(t)`, `l.append(4)`, `t = tuple(l)` |
| `t = (1, [2, 3])`, then `t[1].append(4)` | works: the list inside can change |
| `return a, b` | gives back a tuple |
| `{(1, 2): "ok"}` / `{[1, 2]: "no"}` | a tuple can be a dict key / TypeError: unhashable type: 'list' |

| | String | List | Tuple |
|---|---|---|---|
| Written as | `' '` or `" "` | `[ ]` | `( )` |
| Can change? | No | Yes | No |
| Indexed? | Yes | Yes | Yes |
| Methods | upper, strip, split, replace | append, insert, remove, pop, sort | count, index |
| Use for | text | data that changes | fixed data, dict keys |

## 7. Dictionaries and sets (Week 5)

**Dict** `{key: value}`: keys are unique and cannot change (str, int, tuple). It keeps the order you added things in.

| Job | Code | Note |
|---|---|---|
| Read | `d["k"]` | KeyError if missing |
| Safe read | `d.get("k")`, `d.get("k", 0)` | None / 0 if missing |
| Add or change | `d["k"] = v`, `d.update({"a": 1})` | same key: value is replaced |
| Delete | `del d["k"]` | KeyError if missing |
| Remove and return | `d.pop("k")`, `d.pop("k", None)` | the second never errors |
| Remove the last added | `d.popitem()` | returns a `(key, value)` tuple |
| Empty it | `d.clear()` | |
| Loop | `for k in d`, `d.values()`, `for k, v in d.items()` | `for k in d` gives keys |
| Check | `"k" in d`, `v in d.values()` | `in` checks keys only |
| Key with the biggest value | `max(d, key=d.get)` | `min(d, key=d.get)` for the smallest |
| Count things | `freq[ch] = freq.get(ch, 0) + 1` | or `if ch in freq:` … `else:` … |
| Nested | `books[101]["available"] = False` | a dict inside a dict |

| Code | Result |
|---|---|
| `{"a": 1, "a": 2}` | `{'a': 2}` (the last one wins) |
| `{1: "a", True: "b"}` | `{1: 'b'}` (True equals 1, so it is the same key) |
| `{[1]: 2}` | TypeError: unhashable type: 'list' |
| `for k in d: del d[k]` | RuntimeError: dictionary changed size during iteration. Loop over `list(d)` |
| `sorted(d)` | a sorted list of the keys |

**Set** `{1, 2}`: no order, no duplicates, no index. An empty set is `set()`.

| Job | Code |
|---|---|
| Add one / many | `s.add(x)`, `s.update([x, y])` |
| Remove | `s.remove(x)` (KeyError if missing), `s.discard(x)` (no error) |
| Remove any one / all | `s.pop()`, `s.clear()` |
| Union: in A or B | `A \| B`, `A.union(B)` |
| Intersection: in both | `A & B`, `A.intersection(B)` |
| Difference: in A, not in B | `A - B`, `A.difference(B)` |
| Symmetric difference: in only one | `A ^ B`, `A.symmetric_difference(B)` |
| Subset / superset | `A <= B` (`issubset`), `A >= B` (`issuperset`) |
| A set that cannot change | `frozenset({1, 2})` (it has no `add`) |

With `A = {1, 2, 4, 5}` and `B = {3, 4, 5, 6, 7}`: `A | B` = {1, 2, 3, 4, 5, 6, 7} · `A & B` = {4, 5} · `A - B` = {1, 2} · `A ^ B` = {1, 2, 3, 6, 7}.

| Code | Result |
|---|---|
| `s[0]` | TypeError: 'set' object is not subscriptable |
| `{}` | an empty dict, not a set |
| `set("hello")` | 4 items: h, e, l, o |
| `print({"Python", "Java"})` | the order can change from run to run. It can differ from the sample and still be right |
| `sorted(s)` | a sorted list |

## 8. Functions (Week 6–7)

| Built-in | Does |
|---|---|
| `type(x)`, `id(x)`, `len(x)` | the class of x, its memory id, the number of items |
| `int() float() str() list() tuple() set() dict()` | convert |
| `sum()`, `min()`, `max()` | total, smallest, largest (`max(words, key=len)`) |
| `abs(-12.5)`, `round(45.876, 2)` | 12.5, 45.88 |
| `sorted(x, reverse=True)` | a new sorted list (works on a str, set or dict too) |
| `enumerate(x, start=1)` | pairs `(1, item)`, `(2, item)` … |
| `zip(a, b)` | pairs items from both. Stops at the shorter one |
| `map(int, items)` | runs `int` on every item |
| `range()`, `print()`, `input()` | numbers, output, input |

```python
def calculate_math(no1, no2):            # no1, no2 are parameters
    return no1 + no2, no1 - no2          # two values come back as a tuple

total, diff = calculate_math(10, 20)     # 10, 20 are arguments
```

| Argument kind | Example | Meaning |
|---|---|---|
| Positional | `f(10, 20)` | matched by order |
| Keyword | `f(sem=3, name="Jeet")` | matched by name, any order |
| Default | `def f(name, branch="BCA")` | can be left out |
| `*args` | `def f(*nums)` | extra values arrive as a **tuple** |
| `**kwargs` | `def f(**details)` | extra name=value pairs arrive as a **dict** |
| Full order | `def f(a, b=2, *args, **kwargs)` | |
| Spread into a call | `f(*[1, 2, 3])`, `f(**{"a": 1})` | list → positional, dict → keyword |

| Trap | Result |
|---|---|
| No `return` | the function gives None. `print(f())` prints f's own output, then `None` |
| `def main():` but no `main()` call | nothing runs |
| `def f(a=1, b):` | SyntaxError: parameter without a default follows parameter with a default |
| `f(a=1, 2)` | SyntaxError: positional argument follows keyword argument |
| `def add(x, l=[])` | the same list stays between calls: `add(1)` → [1], then `add(2)` → [1, 2] |
| `return` inside a loop | ends the whole function at once |
| A variable made inside a function | is gone after the call. To change an outside one, write `global x` |
| `sum = 0`, later `sum(marks)` | TypeError: 'int' object is not callable |

## 9. OOP: classes and objects (Assignment-3)

| Word | Meaning |
|---|---|
| class | a blueprint: `class Car:` |
| object | a thing made from it: `c = Car("MG", "Red")` |
| `__init__` | the constructor. It runs by itself when the object is made |
| `self` | the current object. The first parameter of every method |
| instance variable | `self.brand`. Each object has its own |
| class variable | written in the class body. All objects share it |
| method | a function inside a class. Call it as `c.show()` |
| `__str__` | must **return** a string. `print(obj)` uses it |

```python
class Employee:
    emp_count = 0                        # class variable
    def __init__(self, name):
        self.name = name                 # instance variable
        Employee.emp_count += 1          # use the class name
    def __str__(self):
        return "Employee: " + self.name

e = Employee("Amit")
print(e, Employee.emp_count)             # Employee: Amit 1
```

| Inheritance | Shape | Code |
|---|---|---|
| Single | Person → Student | `class Student(Person):` |
| Multilevel | Vehicle → Car → SportsCar | `class SportsCar(Car):` |
| Multiple | Father + Mother → Child | `class Child(Father, Mother):` |
| Hierarchical | Employee → Manager, Developer | two classes with one parent |
| Hybrid | a mix of these | |

```python
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)      # the parent sets name and age
        self.subject = subject
```

**Overriding:** the child writes a method with the same name as the parent's. **Polymorphism:** the same call does different work for different classes.

```python
for e in [Manager("Amit", 50000), Intern("Karan")]:
    print(type(e).__name__, e.calculate_salary())   # each class runs its own version
```

**Abstract class:** a base class with at least one `@abstractmethod`. You cannot make its object. A child must write every abstract method.

```python
from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send_message(self, user, text):
        pass

# Notification() -> TypeError: Can't instantiate abstract class Notification
#                   without an implementation for abstract method 'send_message'
```

| Trap | Result |
|---|---|
| `def area():` (no `self`) in class Circle | TypeError: Circle.area() takes 0 positional arguments but 1 was given |
| `self.count += 1` for a class variable | makes a new variable on that object. The class count stays 0. Write `ClassName.count += 1` |
| Child `__init__` without `super().__init__()` | the parent's variables are missing: AttributeError |
| Two methods with the same name | Python has no overloading. The last one wins |
| Both parents have the same method | the first parent wins (`Child.mro()` → Child, Father, Mother, object) |
| No `__str__` | `print(obj)` shows `<__main__.Book object at 0x…>` |
| `__str__` that prints instead of returning | TypeError: __str__ returned non-string (type NoneType) |
| Child skips an abstract method | the child is abstract too (same TypeError) |
| Class name for output | `type(obj).__name__` → `"Manager"` |
| `isinstance(obj, Person)` | True for objects of child classes too |

| Formula in the bank | Code |
|---|---|
| Circle area, perimeter | `3.14 * r * r`, `2 * 3.14 * r` |
| Rectangle area, perimeter | `l * b`, `2 * (l + b)` |
| Triangle (Heron) | `s = (a + b + c) / 2`, then `(s * (s - a) * (s - b) * (s - c)) ** 0.5` |
| Simple interest | `p * r * t / 100` |
| BMI | `weight / height ** 2` |
| 10% raise / 10% discount | `salary * 1.10` / `total * 0.10` |

## 10. Exam patterns

```python
while True:                              # every menu question
    print("1. Add  2. Search  3. Exit")
    choice = input("Choice: ")
    if choice == "1":
        ...
    elif choice == "2":
        ...
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
```

| Question type | Key idea |
|---|---|
| Words, characters | `len(s.split())`, `len(s)`, `len(s.replace(" ", ""))` |
| Word frequency | `for w in s.lower().split(): freq[w] = freq.get(w, 0) + 1` |
| Find and replace | `s.count(word)`, then `s.replace(word, new)` |
| Common / only-in lists | loop with `in` (keeps order), or sets `&` and `-` (lose order) |
| Above average | `avg = sum(m) / len(m)`, then count `x > avg` |
| Positive / negative / zero | `if x > 0` … `elif x < 0` … `else` |
| Highest / lowest key | `max(d, key=d.get)`, `min(d, key=d.get)` |
| Merge dicts, add values | copy d1, then `res[k] = res.get(k, 0) + v` for each pair in d2 |
| Stock or book checks | `if k not in d` → `elif` not enough or already issued → `else` change it |
| Fixed-format ID `YYCCCNNN` | `sid[:2]`, `sid[2:5]`, `sid[5:]` with `isdigit()`, `isalpha()`, `isupper()` |
| Grades | `>= 75` A, `>= 60` B, `>= 40` C, else F |
| Two parallel lists | `i = items.index(name)`, then `items.pop(i)` and `prices.pop(i)` |
| Objects in a list | `for o in objs: total += o.calculate_fare()` |
| No duplicate seat | loop over the list and compare `t.seat == seat` before adding |

## 11. Your own files: lines that give wrong output

Each file was run with the sample input from its question. Only what goes wrong is listed.

| File | Line | What goes wrong |
|---|---|---|
| `Assignment -2\1.py` | whole file | Title Case is never printed |
| `Assignment -2\4.py` | `l.append(n)` | stores text, so the list prints `['10', '20', '30', '40', '50']`. Length is not printed |
| `Assignment -2\5.py` | `t=("red","green","blue")`, `print(t[n])` | only 3 colours, and `index('blue')` is never used |
| `Assignment -2\9.py` | `t=("red","green","blue")` | prints `Roll No : red`. The tuple must hold roll no, name, course |
| `Assignment -2\10.py` | `if(n[i] == 'a' or ... n[i] == 'u'):` | only small vowels count. "Welcome to CHARUSAT" gives 4, not 7 |
| `Assignment -2\11.py` | `if(n == rn):` | no `else`, so a non-palindrome prints nothing |
| `Assignment -2\13.py` | `nl=list(set(l))` | the order is lost (this run printed `['30', '20', '10']`), and items are text |
| `Assignment -2\15.py` | `print(sum)` | prints the sum (60 for 10 20 30), not the average (20) |
| `Assignment -2\16.py` | `greatest = 0`, `great = 0` and the nested loop | input 10 20 30 prints `30 + 0`. Second largest is 20 |
| `Assignment -2\19.py` | `for j in dict1.keys():` | a missing ID prints nothing, no "not found" |
| `Assignment -2\20.py` | `per=0` (before the loop) | never reset per student: two students with all 50s give `50.0` and `100.0` |
| `Assignment -2\22.py` | the 12-month dict, `k=0` | asks 12 bills (question says 6). If no bill is above 0, `k + " : "` gives TypeError |
| `Assignment -2\24.py` | `for i in range(6):` | always waits for 6 present roll numbers. The sample has 4 |
| `Assignment -2\27.py` | whole file | `sorted()` is never used. It prints `Hello` |
| `Assignment -2\28.py` | no `main()` call | prints nothing. Also `int(input())` crashes on a rate like `8.0` |
| `Assignment -2\29.py` | `str(bmi(w,h))` with `def bmi(h:float,w:float)`, `*1000` | height and weight are swapped and ×1000 is extra. 70 kg, 1.75 m gives 0.357, not 22.86 |
| Assignment-2 Q30–32 | no files | `*args` multiply, menu calculator, `calculate_grade` are not done |
| `Assignment-3\4.py` | `class Person:` with `name =""`, `course=""` | Person has no `__init__`, and Student never calls its parent, so nothing is inherited |
| Assignment-3 Q5 | no file | multiple inheritance (Father, Mother → Child) is not done |
| `InternalPractice\1.py` | `word+=1` | counts letters, not words. "Python is fun" prints 2 and 11, not `Words: 3` |
| `InternalPractice\2.py` | `consonants=len(str) - vowels - digit - space` | punctuation counts as consonants. "Hi, Python 3!" gives 8; the real count is 6 |
| `InternalPractice\3.py` | `if(s.isspace()):` | tests the whole string, not the letter `i`, so spaces stay. "Never Odd Or Even" gives Not a Palindrome |
| `InternalPractice\4.py` | the `'''` lines | the whole program is one string, so it prints nothing |
| `InternalPractice\7.py` | `list1=list(set(list1))` and the `if` in the loop | the order is lost, and a value between second and highest is missed. `[12, 45, 30, 8]` prints 12, not 30 |
| `InternalPractice\1.py`, `2.py` and `Assignment -2\4.py`, `15.py`, `17.py`, `21.py`, `22.py` | `str = ...`, `dict = ...`, `sum = ...` | works now, but any later `str()`, `dict()` or `sum()` call in that program gives TypeError |

## 12. Viva: quick answers

| Question | Short answer |
|---|---|
| List vs tuple | list `[ ]` can change. Tuple `( )` cannot, is faster, and can be a dict key |
| `==` vs `is` | same value vs same object |
| `/` vs `//` | normal division (float) vs floor division |
| `append` vs `extend` | one item vs every item of a list |
| `remove` vs `pop` vs `del` | by value · by index and returns it · a statement by index |
| `sort()` vs `sorted()` | changes the list and returns None · gives a new list |
| `find` vs `index` | -1 vs ValueError when missing |
| Set `remove` vs `discard` | KeyError vs no error when missing |
| `d[k]` vs `d.get(k)` | KeyError vs None when missing |
| `*args` vs `**kwargs` | tuple vs dict |
| Parameter vs argument | the name in `def` vs the value in the call |
| Class vs object | blueprint vs a real thing made from it |
| `__init__` | constructor. Runs when an object is made |
| `self` | the current object |
| `super()` | reaches the parent class |
| Overriding | a child writes its own version of a parent method |
| Overloading | not in Python. Use default values or `*args` |
| Abstract class | has an `@abstractmethod`. No objects of it. Children must write the method |
| Polymorphism | the same method name does different work in each class |
| Mutable types | list, dict, set |
| Immutable types | int, float, bool, str, tuple, frozenset |
| Dynamic typing | the type is decided at run time |
| Interpreted | the interpreter runs your code. You do not compile it first |
| Kernel | the engine that runs notebook code |
| `break` / `continue` / `pass` | leave the loop / next round / do nothing |
| `input()` gives | always a str |
| Empty set | `set()`, because `{}` is a dict |

## 13. Clubbed problem: CHARUSAT Student Desk

This one program uses every topic above. No answer is in this file. Build it part by part and run it after each part. Plan about 2 hours.

Write it in one Jupyter notebook (one cell per part, run with Shift + Enter) or in one `.py` file. Start with a comment line that has your name and roll no.

### Part A · Data

1. `FEES = (50000, 30000, 6250)` holds the tuition, hostel and bus fee. Unpack it in one line into `TUITION, HOSTEL, BUS`.
2. `COURSES = frozenset({"BCA", "BBA", "MCA"})`
3. `students = {}`. Key: the student ID. Value: the student object.

### Part B · Functions

| Function | It must |
|---|---|
| `check_id(sid)` | return `(True, "Valid")` or `(False, reason)`. Check in the order of the reasons below |
| `get_grade(percent)` | return `A` (75 and above), `B` (60 and above), `C` (40 and above), else `F` |
| `mark_stats(*marks)` | return `(total, average, highest)`, with the average rounded to 2 places. Call it as `mark_stats(*s.marks)` |
| `make_email(sid, domain="charusat.edu.in")` | return the ID in lowercase + `@` + domain. For MCA students pass `domain="mca.charusat.edu.in"` as a keyword argument |
| `print_card(**info)` | print each pair as `key : value`, one per line |

Reasons for `check_id`, in this order:

1. `must have exactly 8 characters`
2. `first 2 characters must be digits`
3. `course code must be uppercase letters`
4. `course must be BCA, BBA or MCA`
5. `last 3 characters must be digits`

### Part C · Classes

| Class | Parent | It must have |
|---|---|---|
| `Payable` | `ABC` | an abstract method `fee()` |
| `Person` | none | `__init__(self, name)` that stores `name.strip().title()` |
| `Student` | `Person, Payable` | class variable `count`. `__init__(self, sid, name, marks)` calls `super().__init__(name)` and adds 1 to `count`. `percentage()`: the average of the marks, 2 places. `grade()`. `fee()`: returns `TUITION`. `discount()`: `self.fee() // 10` when the percentage is 85 or more and no mark is below 60, else 0. `__str__` returns `24BCA001 \| Krupa Pathak \| 80.0% \| Grade A` |
| `HostelStudent` | `Student` | an extra `room`. `fee()` returns `super().fee() + HOSTEL` |
| `DayScholar` | `Student` | an extra `bus` (True or False). `fee()` adds `BUS` only when `bus` is True |

- `discount()` sits in `Student`, but the `self.fee()` inside it runs the child's own `fee()`.
- Add one comment that shows what `Payable()` gives, with the exact error.

Before the menu, put these 3 students into `students`, in this order:

```python
HostelStudent("24BCA001", "krupa pathak", [80, 70, 90], "B-204")
DayScholar("24BCA121", "rohan mehta", [55, 65, 60], True)
DayScholar("23MCA045", "meera shah", [35, 30, 45], False)
```

### Part D · Menu

Print this menu before every choice, inside `while True`:

```
===== CHARUSAT STUDENT DESK =====
1.Add 2.Show all 3.Search 4.Delete 5.Undo last add
6.Attendance 7.Class report 8.Fee report 9.Exit
```

- Keep the choice as text. A letter prints `Invalid choice` and must not crash.
- Options 2, 6, 7 and 8 print `No students yet.` when `students` is empty.

**1 · Add**

- ID: ask again until it is valid. `0` goes back to the menu. A bad ID prints `Invalid: <reason>`. An ID already in `students` prints `ID already exists`. Use `continue`.
- Name: ask until it has only letters and spaces. Else print `Name must have letters and spaces only`.
- Marks: 3 marks on one line. Ask until there are exactly 3 whole numbers from 0 to 100. Check them with a `for` loop and `break`. Else print `Marks must be 3 whole numbers from 0 to 100`.
- `Hostel or Day scholar (H/D)`: `H` asks `Room no` and makes a `HostelStudent`. Any other answer asks `College bus (y/n)` and makes a `DayScholar`.
- Print `Added: <student>`. If the last 3 digits read the same backwards (like `232`), also print `Lucky roll number!`

**2 · Show all**

- Show the IDs in sorted order, numbered from 1 with `enumerate`. Print each with `print(i, student, sep=". ")`.
- Then print `Students now: <len> | Students ever added: <Student.count>`.

**3 · Search**

- Read an ID or a part of a name. First try `students.get(text.upper())`.
- If that `is None`, show every student whose name has the text in it (ignore case).
- For each match call `print_card()` with `ID, Name, Type, Marks, Total, Average, Highest, Email, Fee, Discount, Net`. Type is the class name. Net is fee minus discount.
- Then print 4 installments of Net on one line with `end`, for the months in `range(1, 13, 3)`, as `Installments: M1=… M4=… M7=… M10=…`. Each one is `Net // 4`. The last one also gets `Net % 4`.
- No match prints `Student not found`.

**4 · Delete**: use `pop(id, None)`. Print `Deleted: <name>` or `Student not found`. The case of the ID does not matter.

**5 · Undo last add**: use `popitem()`. Print `Undo: removed <id> (<name>)` or `Nothing to undo`.

**6 · Attendance**

- Read the present IDs on one line into a set. The case does not matter.
- Print `Present` (use `&`), `Absent` (`-`), `Not registered` (`-`) and `Mismatch` (`^`). Sort each one and join it with `", "`. Print `(none)` when it is empty.
- Print `IDs seen today` (the size of the union, `|`) and `Attendance: <x>%` (2 places).
- Split the present students into labs by the last 3 digits: even goes to `Lab-A`, odd to `Lab-B`. Decide with `roll & 1`, not `%`.

**7 · Class report**

- Count the grades into `{'A': 0, 'B': 0, 'C': 0, 'F': 0}` with a loop.
- Find the topper and the runner-up without `sort()`, `sorted()` or `max()`. Move the old topper down with one multiple assignment. With only 1 student the runner-up is `(none)`.
- Print the class average of the percentages (2 places) and the failed count.

**8 · Fee report**

- Loop over all the objects and call `fee()` and `discount()` on each: `<id> <name> (<Type>) -> Fee: x | Discount: y | Net: z`.
- Keep each Net in a dict. Print the total collection, then the highest Net, found with `max(d, key=d.get)`.
- Print the total after 3 years if fees rise 8% every year: `total * 1.08 ** 3`, 2 places.

**9 · Exit**: print `Thank you!` and leave the loop with `break`.

### Sample run

Your output must match this. `[menu]` stands for the 3 menu lines again.

```
===== CHARUSAT STUDENT DESK =====
1.Add 2.Show all 3.Search 4.Delete 5.Undo last add
6.Attendance 7.Class report 8.Fee report 9.Exit
Choice: 1
ID (0 = back): 24bca7
Invalid: must have exactly 8 characters
ID (0 = back): 24bca007
Invalid: course code must be uppercase letters
ID (0 = back): 24BCA001
ID already exists
ID (0 = back): 24BBA232
Name: aarav patel1
Name must have letters and spaces only
Name: aarav patel
3 marks: 95 88
Marks must be 3 whole numbers from 0 to 100
3 marks: 95 88 191
Marks must be 3 whole numbers from 0 to 100
3 marks: 95 88 91
Hostel or Day scholar (H/D): H
Room no: C-101
Added: 24BBA232 | Aarav Patel | 91.33% | Grade A
Lucky roll number!
[menu]
Choice: 2
1. 23MCA045 | Meera Shah | 36.67% | Grade F
2. 24BBA232 | Aarav Patel | 91.33% | Grade A
3. 24BCA001 | Krupa Pathak | 80.0% | Grade A
4. 24BCA121 | Rohan Mehta | 60.0% | Grade B
Students now: 4 | Students ever added: 4
[menu]
Choice: 3
ID or part of name: 24bca121
ID : 24BCA121
Name : Rohan Mehta
Type : DayScholar
Marks : [55, 65, 60]
Total : 180
Average : 60.0
Highest : 65
Email : 24bca121@charusat.edu.in
Fee : 56250
Discount : 0
Net : 56250
Installments: M1=14062 M4=14062 M7=14062 M10=14064
[menu]
Choice: 3
ID or part of name: sha
ID : 23MCA045
Name : Meera Shah
Type : DayScholar
Marks : [35, 30, 45]
Total : 110
Average : 36.67
Highest : 45
Email : 23mca045@mca.charusat.edu.in
Fee : 50000
Discount : 0
Net : 50000
Installments: M1=12500 M4=12500 M7=12500 M10=12500
[menu]
Choice: 3
ID or part of name: xyz
Student not found
[menu]
Choice: 6
Present IDs: 24BCA001 24bca121 24BBA232 22BCA999
Present: 24BBA232, 24BCA001, 24BCA121
Absent: 23MCA045
Not registered: 22BCA999
Mismatch: 22BCA999, 23MCA045
IDs seen today: 5
Attendance: 75.0%
Lab-A: 24BBA232
Lab-B: 24BCA001, 24BCA121
[menu]
Choice: 7
Grade count: {'A': 2, 'B': 1, 'C': 0, 'F': 1}
Topper: Aarav Patel (91.33%)
Runner-up: Krupa Pathak (80.0%)
Class average: 67.0%
Failed: 1
[menu]
Choice: 8
24BCA001 Krupa Pathak (HostelStudent) -> Fee: 80000 | Discount: 0 | Net: 80000
24BCA121 Rohan Mehta (DayScholar) -> Fee: 56250 | Discount: 0 | Net: 56250
23MCA045 Meera Shah (DayScholar) -> Fee: 50000 | Discount: 0 | Net: 50000
24BBA232 Aarav Patel (HostelStudent) -> Fee: 80000 | Discount: 8000 | Net: 72000
Total collection: Rs. 258250
Highest net fee: 24BCA001 (Rs. 80000)
After 3 years at 8% rise: Rs. 325320.62
[menu]
Choice: 4
ID to delete: 23mca045
Deleted: Meera Shah
[menu]
Choice: 4
ID to delete: 23MCA045
Student not found
[menu]
Choice: 5
Undo: removed 24BBA232 (Aarav Patel)
[menu]
Choice: 2
1. 24BCA001 | Krupa Pathak | 80.0% | Grade A
2. 24BCA121 | Rohan Mehta | 60.0% | Grade B
Students now: 2 | Students ever added: 4
[menu]
Choice: x
Invalid choice
[menu]
Choice: 9
Thank you!
```

### Topic checklist

Tick each topic once your program uses it.

| Topic | Where it is used |
|---|---|
| Comments, notebook cells | the header, one cell per part |
| `int`, `float`, `str`, `bool`, `None` | marks, average, names, `bus`, the `get()` result |
| `list`, `tuple`, `range`, `dict`, `set`, `frozenset` | marks, `FEES`, months, `students`, attendance, `COURSES` |
| Unpacking, multiple assignment | `TUITION, HOSTEL, BUS = FEES`, `ok, reason = check_id(sid)`, the topper swap |
| Type conversion | `int()` and `map()` on the marks |
| `/ // % **` | percentage, installments, the 3-year total |
| Comparison, `and`, `or`, `not` | grades, discount, `if not ok` |
| `in`, `is` | `sid in students`, `s is None` |
| Bitwise | `roll & 1` |
| `print` with `sep` and `end` | Show all, installments |
| `if / elif / else`, nested `if` | grades, the menu, search |
| `while`, `for`, `break`, `continue` | the menu, the ID loop, the marks check |
| String slicing and methods | `check_id`, `strip().title()`, `[::-1]`, `split`, `join`, `upper`, `lower` |
| List methods and built-ins | `append`, `len`, `sum`, `min`, `max`, `round`, `sorted`, `enumerate`, `type` |
| Dict methods | `get`, `pop`, `popitem`, `items`, `values`, `max(d, key=d.get)` |
| Set operations | `\|`, `&`, `-`, `^` |
| Function arguments | default, keyword, `*args`, `**kwargs`, many return values |
| Class, object, `__init__`, `self`, class variable, `__str__` | Part C |
| Single, multilevel, multiple, hierarchical inheritance | Part C |
| `super()`, overriding, polymorphism, abstract class | `fee()`, `discount()`, `Payable` |
