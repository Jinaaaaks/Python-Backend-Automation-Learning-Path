# Lesson 1.2: Operators & Conditionals — Examples

age = 21
gpa = 3.8
is_student = True

# --- Arithmetic operators ---
print(10 / 3)    # 3.333... regular division, always returns a float
print(10 // 3)   # 3       floor division, drops the decimal
print(10 % 3)    # 1       modulo, gives the remainder
print(10 ** 2)   # 100      exponent

print("---")

# --- Comparison operators (always return bool) ---
print(age == 21)   # True
print(age != 21)   # False
print(age > 18)    # True
print(age >= 21)   # True

print("---")

# --- Logical operators ---
print(age >= 18 and is_student)   # True — both conditions are true
print(age >= 18 or is_student)    # True — at least one is true
print(not is_student)              # False — flips True to False

print("---")

# --- if / elif / else ---
# Python checks top to bottom, runs the FIRST true condition, then stops
if age >= 21:
    print("You can enter.")
elif age >= 18:
    print("You're an adult, but not 21 yet.")
else:
    print("Not an adult yet.")

# Note: even though "age >= 18" is ALSO true here, Python never checks it
# because "age >= 21" already matched first. This is the key behavior
# of elif vs writing separate if statements — see the reflection question.
