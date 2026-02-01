"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    seen = set()

    for pid in product_ids:
        if pid in seen:
            return True
        seen.add(pid)

    return False

# Justification:
# I chose a set because it supports fast membership checking and prevents duplicates.
# Lookup and insertion operations are O(1) on average, making this efficient even
# for large collections of product IDs.

"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""

class TaskQueue:
    def __init__(self):
        self.queue = deque()

    def add_task(self, task):
        self.queue.append(task)

    def remove_oldest_task(self):
        if self.queue:
            return self.queue.popleft()
        return None

# Justification:
# I chose a queue because tasks must be processed in the order they were added (FIFO).
# Enqueue and dequeue operations are O(1), making this structure reliable and scalable
# for managing ordered tasks.


"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        self.unique_values = set()

    def add(self, value):
        self.unique_values.add(value)

    def get_unique_count(self):
        return len(self.unique_values)

# Justification:
# I chose a set because it automatically enforces uniqueness and ignores duplicates.
# Insert operations are O(1) on average, and counting unique values is efficient,
# making this ideal for tracking distinct values in a data stream.

