# Master Question: CHARUSAT Fest Stall

**24BCA095** · Built from the 39 practice questions in `CAUE302_Internal_Practical_Practice_Questions.pdf`. It uses 26 of them in one program. No answer is included.

Plan about 90 minutes. Short on time? Do Parts A–C and menu options 1–5 first (about 45 minutes).

You run a stall at the college fest. Write one program that does 4 jobs: log in a student, sell items from stock, take payment from the student's wallet, and print reports.

## Part A · Classes

| Class | Parent | It must have |
|---|---|---|
| `Item` | `ABC` | class variable `count`. `__init__(self, name, price)` adds 1 to `count`. Abstract method `final_price()`. `__str__` returns `pen \| Rs. 10 \| Stationery` (name, final price, class name) |
| `Stationery` | `Item` | `final_price()` returns the price |
| `Snack` | `Item` | `final_price()` returns the price + 5% GST, rounded to 2 places |
| `Merch` | `Item` | an extra `size`, set after `super().__init__(name, price)`. `final_price()` returns the price + 50. Its own `__str__` adds ` \| Size: M` to `super().__str__()` |
| `Wallet` | none | `__init__(self, holder, balance)`, `deposit(amount)`, `withdraw(amount)` that returns True, and `__str__` that returns `24BCA095 \| Balance: Rs. 600`. Keep the balance rounded to 2 places |
| `StudentWallet` | `Wallet` | overrides `withdraw()`: if the balance would fall below Rs. 100, print `Payment denied: minimum balance of Rs. 100 required` and return False. `add_cashback(self, bill, rate=2)` deposits rate% of the bill (2 places) and prints `Cashback added: <x>` |

| Function | It must |
|---|---|
| `check_id(sid)` | return the reason text for a bad ID, or `""` for a good one |
| `is_prime(n)` | return True or False, using a `for` loop and `break` |

- Add one comment that shows what `Item("x", 1)` gives, with the exact error.
- `__str__` in `Item` calls `self.final_price()`, so each child class prints its own price.

## Part B · Data at the start

Copy this as it is, below your classes.

```python
items = {
    "pen": Stationery("pen", 10),
    "book": Stationery("book", 60),
    "samosa": Snack("samosa", 20),
    "tshirt": Merch("tshirt", 300, "M"),
}
stock = {"pen": 50, "book": 20, "samosa": 30, "tshirt": 5}
past = {"Mon": 2200, "Tue": 1850, "Wed": 2400, "Thu": 1990, "Fri": 2100}
cart_names = []     # the cart is 2 parallel lists
cart_qty = []
bills = []          # amounts of the paid bills
```

Bill numbers start at 101 and go up by 1 for each paid bill.

## Part C · Login

- Ask `Student ID` again and again until it is valid.
- A valid ID has 8 characters in the form `YYCCCNNN`: 2 digits, 3 capital letters, 3 digits.
- A bad ID prints `<id> -> Invalid (<reason>)`. Check the rules in this order:
    1. `must have exactly 8 characters`
    2. `first 2 characters must be digits`
    3. `course code must be uppercase letters`
    4. `last 3 characters must be digits`
- A valid ID prints `<id> -> Valid | Year: 20YY | Course: CCC | Roll: NNN`, then `Email: <id in lowercase>@charusat.edu.in`.
- Then make `wallet = StudentWallet(sid, 600)` and print `Wallet: <wallet>`.

## Part D · Menu

Print this menu before every choice, inside `while True`:

```
========== FEST STALL ==========
1.Items 2.Add 3.Remove 4.Cart 5.Checkout
6.Top up 7.Restock 8.Day report 9.Feedback 0.Exit
```

- Keep the choice as text. Anything else prints `Invalid choice`.
- The item name typed by the user ignores case and spaces at the ends.

**1 · Items**

- For every item print `<item> | Stock: <n>`. Use `print()` on the object, so `__str__` runs.
- Then print `Items created: <Item.count>`.

**2 · Add**

- Ask `Item`. A name not in `items` prints `Product not found`.
- Ask `Quantity`. If it is not a whole number of 1 or more, print `Invalid quantity`.
- More than the stock prints `Insufficient stock. Available: <n>`.
- Else take it out of `stock` at once. If the item is already in the cart, add to its quantity. Else append to both lists.
- Print `Added to cart. Remaining stock of <item>: <n>`.

**3 · Remove**

- Ask `Item`. Find it with `index()`. Put its quantity back into `stock`, then `pop()` it from both lists.
- Print `Removed <item>. Stock of <item>: <n>`, or `Item not in cart`.

**4 · Cart**

- Print each line as `<item> x <qty> = <final price × qty>`, then `Total: <sum>`. Round to 2 places.
- An empty cart prints `Cart is empty`.

**5 · Checkout**

1. An empty cart prints `Cart is empty`.
2. Print `Total: <x>`.
3. If the total is above 500, take 10% off and print `Discount (10%): <x>`.
4. Ask `Coupon (Enter to skip)`, ignoring case. `SAVE10` takes another 10% off what is left: print `Coupon applied: <cut>`. Any other code that is not empty prints `Invalid coupon code.`
5. Print `Payable Amount: <x>`.
6. Pay with `wallet.withdraw()`.
    - **Paid:** give the next bill number, add the amount to `bills`, and print `Payment done. Bill No: <n>`. If the bill number is prime, print `Lucky prime bill number!` Then call `add_cashback()` with the default rate, print the wallet, and empty the cart.
    - **Denied:** print `Cart kept. Top up the wallet or remove items.` The cart stays as it is.

**6 · Top up**: ask `Amount`. A whole number of 1 or more goes into the wallet with `deposit()`, then print the wallet. Else print `Invalid amount`.

**7 · Restock**

- Read one line of pairs, such as `pen 25 cap 10`. An odd number of words, or a quantity that is not a number, prints `Invalid delivery`.
- Build a dict from the pairs. Merge it into `stock` by adding the quantities of items already there.
- A name not in `stock` is not added. Print `Stock: <dict>`, then `Not sold here: <names>`, or `(none)`.

**8 · Day report**

- Copy `past` and add `Sat` with today's total of `bills`, rounded to 2 places.
- Print all days on one line: `Mon: 2200 | Tue: 1850 | … | Sat: <x>`.
- Print `Highest` and `Lowest` as `<day> - Rs. <x>`. Find them with `max(d, key=d.get)` and `min(d, key=d.get)`.
- Print `Total`, `Average` (2 places) and `Days above average`.
- Print `Second highest`. Find it with one loop, without `sort()` or `sorted()`.

**9 · Feedback**

- Ask `Feedback`. An empty line prints `No feedback given`.
- Print `Words`, `Characters (with spaces)` and `Characters (without spaces)`.
- Print `Vowels | Consonants | Digits | Spaces` on one line. Count them in one loop with `isalpha()`, `isdigit()` and `isspace()`.
- Print `Longest word`. In a tie, take the first one.
- Print `Palindrome words`, ignoring case, joined with `", "`.
- Print `Palindrome sentence: Yes` or `No`, ignoring case and spaces. Use `[::-1]`.
- Print `Word count`: a dict of the lowercase words and how often each comes.
- Ask `Find word` and `Replace with`. Print `Occurrences: <n>` and `New feedback: <new text>`.

**0 · Exit**: print `Thank you!` and leave the loop with `break`.

## Sample run

Your output must match this. `[menu]` stands for the 3 menu lines again. On the Payable Amount 90 bill, the coupon answer is an empty line (Enter).

```
Student ID: 24bca095
24bca095 -> Invalid (course code must be uppercase letters)
Student ID: 24BCA09
24BCA09 -> Invalid (must have exactly 8 characters)
Student ID: 24BCA095
24BCA095 -> Valid | Year: 2024 | Course: BCA | Roll: 095
Email: 24bca095@charusat.edu.in
Wallet: 24BCA095 | Balance: Rs. 600
========== FEST STALL ==========
1.Items 2.Add 3.Remove 4.Cart 5.Checkout
6.Top up 7.Restock 8.Day report 9.Feedback 0.Exit
Choice: 1
pen | Rs. 10 | Stationery | Stock: 50
book | Rs. 60 | Stationery | Stock: 20
samosa | Rs. 21.0 | Snack | Stock: 30
tshirt | Rs. 350 | Merch | Size: M | Stock: 5
Items created: 4
[menu]
Choice: 2
Item: chips
Product not found
[menu]
Choice: 2
Item: tshirt
Quantity: two
Invalid quantity
[menu]
Choice: 2
Item: tshirt
Quantity: 6
Insufficient stock. Available: 5
[menu]
Choice: 2
Item: tshirt
Quantity: 2
Added to cart. Remaining stock of tshirt: 3
[menu]
Choice: 2
Item: Samosa
Quantity: 3
Added to cart. Remaining stock of samosa: 27
[menu]
Choice: 2
Item: samosa
Quantity: 1
Added to cart. Remaining stock of samosa: 26
[menu]
Choice: 2
Item: pen
Quantity: 3
Added to cart. Remaining stock of pen: 47
[menu]
Choice: 3
Item: book
Item not in cart
[menu]
Choice: 3
Item: pen
Removed pen. Stock of pen: 50
[menu]
Choice: 4
tshirt x 2 = 700
samosa x 4 = 84.0
Total: 784.0
[menu]
Choice: 5
Total: 784.0
Discount (10%): 78.4
Coupon (Enter to skip): FEST50
Invalid coupon code.
Payable Amount: 705.6
Payment denied: minimum balance of Rs. 100 required
Cart kept. Top up the wallet or remove items.
[menu]
Choice: 6
Amount: abc
Invalid amount
[menu]
Choice: 6
Amount: 500
24BCA095 | Balance: Rs. 1100
[menu]
Choice: 5
Total: 784.0
Discount (10%): 78.4
Coupon (Enter to skip): save10
Coupon applied: 70.56
Payable Amount: 635.04
Payment done. Bill No: 101
Lucky prime bill number!
Cashback added: 12.7
24BCA095 | Balance: Rs. 477.66
[menu]
Choice: 4
Cart is empty
[menu]
Choice: 2
Item: pen
Quantity: 3
Added to cart. Remaining stock of pen: 47
[menu]
Choice: 2
Item: book
Quantity: 1
Added to cart. Remaining stock of book: 19
[menu]
Choice: 5
Total: 90
Coupon (Enter to skip):
Payable Amount: 90
Payment done. Bill No: 102
Cashback added: 1.8
24BCA095 | Balance: Rs. 389.46
[menu]
Choice: 7
Delivery (item qty ...): pen 5 book
Invalid delivery
[menu]
Choice: 7
Delivery (item qty ...): pen 25 cap 10 book 5
Stock: {'pen': 72, 'book': 24, 'samosa': 26, 'tshirt': 3}
Not sold here: cap
[menu]
Choice: 8
Mon: 2200 | Tue: 1850 | Wed: 2400 | Thu: 1990 | Fri: 2100 | Sat: 725.04
Highest: Wed - Rs. 2400
Lowest: Sat - Rs. 725.04
Total: 11265.04
Average: 1877.51
Days above average: 4
Second highest: 2200
[menu]
Choice: 9
Feedback: Anna said wow the samosa was good and the tea was a level 10 treat
Words: 15
Characters (with spaces): 66
Characters (without spaces): 52
Vowels: 22 | Consonants: 28 | Digits: 2 | Spaces: 14
Longest word: samosa
Palindrome words: Anna, wow, a, level
Palindrome sentence: No
Word count: {'anna': 1, 'said': 1, 'wow': 1, 'the': 2, 'samosa': 1, 'was': 2, 'good': 1, 'and': 1, 'tea': 1, 'a': 1, 'level': 1, '10': 1, 'treat': 1}
Find word: was
Replace with: is
Occurrences: 2
New feedback: Anna said wow the samosa is good and the tea is a level 10 treat
[menu]
Choice: x
Invalid choice
[menu]
Choice: 0
Thank you!
```

## Practice questions this covers

| Part of your program | Practice questions |
|---|---|
| Login | Q20 |
| `Item` classes | Q16, Q17, Q18, Q26, Q37 |
| Wallet classes | Q24 |
| Items list, cart totals | Q25, Q27, Q28, Q38 |
| 2 · Add | Q11 |
| 3 · Remove, 4 · Cart, 5 · Checkout | Q22, Q28 |
| Lucky bill number | Q29 |
| 7 · Restock | Q12, Q6 |
| 8 · Day report | Q33, Q5, Q7 |
| 9 · Feedback | Q1, Q2, Q3, Q4, Q10, Q19 |
| The menu | Q14, Q22 |
