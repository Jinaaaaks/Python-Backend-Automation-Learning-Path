# Lesson 1.2: Operators & Conditionals

## Arithmetic operators
Standard math, but two are worth flagging:

```python
10 / 3    # 3.333... → always returns a float, even if evenly divisible
10 // 3   # 3        → floor division, drops the decimal
10 % 3    # 1        → modulo, gives you the REMAINDER
10 ** 2   # 100       → exponent (10 squared)
```

`%` (modulo) feels useless at first but you'll use it constantly — e.g. checking if a number is even (`n % 2 == 0`), or later, paginating API results.

## Comparison operators
These always return a **bool** (`True`/`False`):

```python
age == 21     # equal to
age != 21     # not equal to
age > 18      # greater than
age >= 21     # greater than or equal to
```

⚠️ Common beginner bug: `=` assigns a value, `==` compares two values. Mixing these up is one of the most common errors you'll make early on — Python usually catches it for you with an error, but not always.

## Logical operators
Combine multiple conditions:

```python
age >= 18 and is_student   # both must be True
age >= 18 or is_student    # at least one must be True
not is_student              # flips True → False
```

## Conditionals: if / elif / else

This is where your boolean logic actually controls what your program *does*:

```python
if age >= 21:
    print("You can enter.")
elif age >= 18:
    print("You're an adult, but not 21 yet.")
else:
    print("Not an adult yet.")
```

**How Python reads this:** it checks conditions top to bottom, runs the FIRST one that's `True`, then skips the rest entirely — even if a later condition would also be true. Order matters.

---

## 🧠 Mini Challenge

Using the `age`, `gpa`, and `is_student` variables from before, write a conditional that prints one of three messages:
- If `is_student` is `True` AND `gpa` is 3.5 or higher → `"Dean's list material."`
- If `is_student` is `True` and `gpa` is below 3.5 → `"Keep pushing, you've got this."`
- If `is_student` is `False` → `"Not currently enrolled."`

Try it in `challenge_operators.py`.

## 🔍 Reflection Question

What do you think happens if you write two `if` statements back-to-back (not `elif`) where BOTH conditions could technically be true? Try it and see if the behavior matches what you'd expect from an `if/elif` chain.

---
**Next:** Loops & Functions (Lesson 1.3)
