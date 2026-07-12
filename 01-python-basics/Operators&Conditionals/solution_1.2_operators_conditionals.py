# Lesson 1.2: Mini Challenge — Solution

age = 21
gpa = 3.8
is_student = True

if is_student and gpa >= 3.5:
    print("Dean's list material.")
elif is_student and gpa < 3.5:
    print("Keep pushing, you've got this.")
else:
    print("Not currently enrolled.")

# --- Why this works ---
# The first condition combines TWO checks with `and` — both must be True
# for that branch to run. Since is_student is True AND gpa (3.8) >= 3.5,
# this is the branch that executes, and Python stops checking after it.

# --- Reflection answer ---
# If you write two separate `if` statements instead of if/elif:
#
#   if is_student and gpa >= 3.5:
#       print("Dean's list material.")
#   if is_student and gpa < 3.5:
#       print("Keep pushing, you've got this.")
#
# Python checks EACH one independently — it doesn't "remember" that the
# first one already matched. If both were somehow true, BOTH messages
# would print. With elif, only the FIRST true branch runs, and the rest
# are skipped entirely. This matters a lot once you're validating incoming
# data in an API — using if/elif vs separate ifs can change your program's
# behavior in ways that are easy to miss.
