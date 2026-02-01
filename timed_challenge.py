"""
Timed Challenge Question (from timed_challenge.txt):

Write a function that returns only the unique values from a list of integers.
The order of the output does not matter.
"""

def unique_values(numbers):
    if not isinstance(numbers, list):
        return []

    return list(set(numbers))


# -----------------------
# Test Cases
# -----------------------

print(unique_values([4, 7, 4, 1, 7, 9]))      # Normal input with duplicates
print(unique_values([1, 2, 3]))               # Already unique
print(unique_values([]))                      # Empty list
print(unique_values([5, 5, 5]))               # All values the same
print(unique_values([-1, -2, -1, -3]))        # Negative numbers
print(unique_values([0, 0, 1]))               # Zero duplicates
print(unique_values("invalid input"))         # Wrong data type


"""
Reflection on Timed Challenge (200–300 Words)

For this timed challenge, I selected a set as the primary data structure.
The goal was to return only unique values from a list of integers, and the
problem statement specified that the order of the output did not matter.
According to the course resources, sets are optimized for uniqueness and
provide constant-time average performance for insertion and membership
checks, making them the most appropriate choice.

The time limit influenced my decision to choose a set rather than manually
checking for duplicates using a list. Under interview-style conditions,
selecting a data structure that naturally satisfies the problem constraints
allows for faster and more reliable implementation. This approach helped me
focus on correctness, testing, and edge cases instead of additional control
logic.

One trade-off of using a set is that it does not preserve order. However,
because order was not required, this compromise was acceptable. If the
problem required maintaining order, I would have used a combination of a
list and a set, though that would increase complexity under time pressure.

This challenge reinforced the importance of evaluating problem requirements
before coding. Choosing the correct data structure early simplified the
solution, improved efficiency, and made it easier to clearly explain my
approach—skills that are essential in real technical interviews.
"""
