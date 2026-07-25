# Python Data Structures Guide

Data structures are foundational containers used to store, organize, and manipulate collections of data in Python.
Understanding data structures is essential for data pre-processing, handling API payloads, and working with AI models.

---

## Table of Contents

- [Overview of Core Data Structures](#overview-of-core-data-structures)
- [1. Lists (`list`)](#1-lists-list)
    - [Creating Lists](#creating-lists)
    - [Accessing Items](#accessing-items)
    - [Modifying Lists](#modifying-lists)
    - [Common List Methods](#common-list-methods)
    - [Checking Lists](#checking-lists)
- [2. Dictionaries (`dict`)](#2-dictionaries-dict)
    - [Creating Dictionaries](#creating-dictionaries)
    - [Accessing Values](#accessing-values)
    - [Modifying Dictionaries](#modifying-dictionaries)
    - [Dictionary Methods](#dictionary-methods)
    - [Nested Dictionaries](#nested-dictionaries)
- [3. Tuples (`tuple`)](#3-tuples-tuple)
    - [Creating Tuples](#creating-tuples)
    - [Accessing Items](#accessing-items-1)
    - [Tuple Unpacking](#tuple-unpacking)
- [4. Sets (`set`)](#4-sets-set)
    - [Creating Sets](#creating-sets)
    - [Basic Operations](#basic-operations)
    - [Set Mathematical Operations](#set-mathematical-operations)
    - [Fast Membership Testing](#fast-membership-testing)
- [5. List Comprehensions](#5-list-comprehensions)
- [6. Nested Data Structures for AI Payloads](#6-nested-data-structures-for-ai-payloads)
- [7. Data Structure Selection Matrix](#7-data-structure-selection-matrix)

---

## Overview of Core Data Structures

Python provides four primary built-in collection data types:

| Data Structure | Syntax Example     | Ordered    | Mutable | Duplicates Allowed    |
|----------------|--------------------|------------|---------|-----------------------|
| **List**       | `[1, 2, "AI"]`     | Yes        | Yes     | Yes                   |
| **Dictionary** | `{"key": "value"}` | Yes (3.7+) | Yes     | Keys: No, Values: Yes |
| **Tuple**      | `(10, 20)`         | Yes        | No      | Yes                   |
| **Set**        | `{1, 2, 3}`        | No         | Yes     | No                    |

---

## 1. Lists (`list`)

Lists are ordered, mutable sequences that can store items of mixed data types.

Think of a list like:

- A shopping list (milk, eggs, bread)
- A to-do list (tasks in order)
- A playlist (songs in sequence)

### Creating Lists

```python
# Empty list
my_list = []

# List with items
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, True, 3.14]  # Different types OK!
```

### Accessing Items

Lists are indexed starting at 0:

```python
fruits = ["apple", "banana", "orange"]

# Get items by index
print(fruits[0])  # "apple" (first item)
print(fruits[1])  # "banana"
print(fruits[-1])  # "orange" (last item)
print(fruits[-2])  # "banana" (second to last)

# Slicing [start:stop]
print(fruits[0:2])  # ["apple", "banana"]
print(fruits[1:])  # ["banana", "orange"]
```

### Modifying Lists

Lists are mutable—you can modify their contents:

```python
fruits = ["apple", "banana", "orange"]

# Change an item
fruits[0] = "mango"
print(fruits)  # ["mango", "banana", "orange"]

# Add items
fruits.append("grape")  # Add to end
fruits.insert(1, "kiwi")  # Insert at specific index

# Remove items
fruits.remove("banana")  # Remove by value
last = fruits.pop()  # Remove and return last item
del fruits[0]  # Remove by index
```

### Common List Methods

| Method       | Purpose                      |
|--------------|------------------------------|
| `len()`      | Get number of items          |
| `.count()`   | Count occurrences of an item |
| `.index()`   | Find index of an item        |
| `.sort()`    | Sort in-place                |
| `.reverse()` | Reverse list in-place        |
| `.copy()`    | Create a shallow copy        |

```python
numbers = [3, 1, 4, 1, 5, 9]

# Information
print(len(numbers))  # 6 (length)
print(numbers.count(1))  # 2 (count occurrences)
print(numbers.index(4))  # 2 (find index)

# Sorting & reversing
numbers.sort()  # Sort in-place
print(numbers)  # [1, 1, 3, 4, 5, 9]

numbers.reverse()  # Reverse order in-place
print(numbers)  # [9, 5, 4, 3, 1, 1]

# Copying
new_list = numbers.copy()  # Create a copy
```

### Checking Lists

```python
fruits = ["apple", "banana", "orange"]

# Check if item exists
if "apple" in fruits:
    print("Found apple!")

# Check if list is non-empty
if fruits:
    print("List has items")
else:
    print("List is empty")
```

---

## 2. Dictionaries (`dict`)

Dictionaries store data in key-value pairs. They are vital for representing structured information, JSON responses, and
API parameters in AI applications.

Real-world examples:

- Phone book: Name → Phone number
- Product catalog: ID → Product details
- User profile: Username → Settings

### Creating Dictionaries

```python
# Empty dictionary
my_dict = {}

# Dictionary with initial data
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Created with dict() constructor
scores = dict(math=95, english=87, science=92)
```

### Accessing Values

```python
person = {"name": "Alice", "age": 30, "city": "New York"}

# Get values by key
print(person["name"])  # "Alice"
print(person["age"])  # 30

# Safe access using .get()
print(person.get("job"))  # None (avoids KeyError)
print(person.get("job", "Unknown"))  # "Unknown" (default fallback)
```

### Modifying Dictionaries

```python
person = {"name": "Alice", "age": 30}

# Add or update key-value pairs
person["email"] = "alice@email.com"  # Add new key
person["age"] = 31  # Update existing key

# Remove items
del person["email"]  # Remove by key
age = person.pop("age")  # Remove and return value
person.clear()  # Clear all entries
```

### Dictionary Methods

```python
person = {"name": "Alice", "age": 30, "city": "New York"}

# Get keys, values, or items
print(person.keys())  # dict_keys(['name', 'age', 'city'])
print(person.values())  # dict_values(['Alice', 30, 'New York'])
print(person.items())  # dict_items([('name', 'Alice'), ...])

# Check key existence
if "name" in person:
    print("Name found!")

# Bulk update
person.update({"age": 31, "job": "Engineer"})
```

### Nested Dictionaries

```python
# Nested dictionary (common in JSON/API responses)
students = {
    "alice": {"age": 20, "grade": "A"},
    "bob": {"age": 21, "grade": "B"},
    "charlie": {"age": 19, "grade": "A"}
}

# Access nested data
print(students["alice"]["grade"])  # "A"
```

---

## 3. Tuples (`tuple`)

Tuples are ordered, immutable collections. Once created, elements cannot be modified, added, or removed.

Use tuples for data that should remain constant:

- Coordinates `(x, y)`
- RGB colors `(255, 0, 0)`
- Immutable database records
- Multiple return values from functions

### Creating Tuples

```python
# Empty tuple
empty = ()

# Tuple with items
point = (3, 5)
colors = ("red", "green", "blue")

# Single-item tuple requires a trailing comma!
single = (42,)  # Note the comma
not_tuple = (42)  # Evaluates to an integer 42

# Implicit tuple creation
coordinates = 10, 20
```

### Accessing Items

```python
point = (3, 5)
colors = ("red", "green", "blue")

# Indexing
print(point[0])  # 3
print(colors[-1])  # "blue"

# Slicing
print(colors[0:2])  # ("red", "green")
```

### Tuple Unpacking

```python
# Unpack tuple into variables
point = (3, 5)
x, y = point  # x = 3, y = 5

# Multiple variable assignment
a, b, c = 1, 2, 3

# Swap variables without temporary variables
x, y = y, x
```

> **Why Tuples?** Immutability guarantees that values cannot be accidentally altered during execution.

---

## 4. Sets (`set`)

Sets are unordered collections of unique elements. Duplicate items are automatically eliminated upon creation.

Think of sets like:

- A bag of unique items
- Guest list (each person listed once)
- Unique tags or categories

### Creating Sets

```python
# Empty set (must use set(), not {} which creates an empty dict)
empty_set = set()

# Set with values
numbers = {1, 2, 3, 4, 5}

# Deduplicate a list using set()
scores = [85, 90, 85, 92, 90]
unique_scores = set(scores)  # {85, 90, 92}
```

### Basic Operations

```python
colors = {"red", "blue"}

# Add items
colors.add("green")

# Remove items
colors.remove("blue")  # Raises KeyError if item not found
colors.discard("yellow")  # No error if item not found

# Check membership
if "red" in colors:
    print("Red is available")
```

### Set Mathematical Operations

```python
ai_topics = {"llm", "rag", "agents"}
ml_topics = {"regression", "classification", "llm"}

# Intersection (common elements)
overlap = ai_topics.intersection(ml_topics)  # {'llm'}

# Union (combined unique elements)
all_topics = ai_topics.union(ml_topics)  # {'llm', 'rag', 'agents', 'regression', 'classification'}

# Difference (items in first set but not second)
unique_ai = ai_topics.difference(ml_topics)  # {'rag', 'agents'}
```

### Fast Membership Testing

Checking if an element exists in a `set` is significantly faster ($O (1)$ constant time) than searching a `list`
($O (n)$ linear time):

```python
allowed_users = {"alice", "bob", "charlie"}

if "alice" in allowed_users:  # O(1) lookup
    print("Access granted")
```

---

## 5. List Comprehensions

List comprehensions provide a concise syntax for constructing new lists from existing iterables.

### Syntax Comparison

```python
prompts = ["  hello  ", " explain python ", "summarize text"]

# Traditional loop approach
clean_prompts = []
for p in prompts:
    clean_prompts.append(p.strip().title())

# List comprehension approach (Preferred)
clean_prompts = [p.strip().title() for p in prompts]

# List comprehension with filtering condition
long_prompts = [p.strip() for p in prompts if len(p.strip()) > 10]
```

---

## 6. Nested Data Structures for AI Payloads

Modern AI APIs (such as OpenAI, Gemini, or Anthropic Claude) use nested dictionaries and lists (JSON payload structure)
to manage chat conversations:

```python
# Chat completion request payload structure
chat_history = [
    {
        "role": "system",
        "content": "You are a senior Python tutor."
    },
    {
        "role": "user",
        "content": "What is the difference between a list and a tuple?"
    },
    {
        "role": "assistant",
        "content": "Lists are mutable and defined with [], while tuples are immutable and defined with ()."
    }
]

# Append a new user query to conversation history
chat_history.append({
    "role": "user",
    "content": "Give me an example of when to use a tuple."
})

# Access latest query content
latest_query = chat_history[-1]["content"]
```

---

## 7. Data Structure Selection Matrix

| Use Case                                          | Best Data Structure | Example                                   |
|---------------------------------------------------|---------------------|-------------------------------------------|
| Sequential list of items that changes dynamically | **List**            | Message history, batch inputs             |
| Key-value lookups, configurations, JSON responses | **Dictionary**      | API request payloads, hyperparameters     |
| Fixed values that must not change                 | **Tuple**           | Image dimensions `(H, W)`, RGB colors     |
| Removing duplicate records, fast lookup           | **Set**             | Unique vocabulary terms, deduplicated IDs |
