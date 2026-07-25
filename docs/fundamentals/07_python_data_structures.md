# Python Data Structures Guide

Data structures are foundational containers used to store, organize, and manipulate collections of data in Python.
Understanding data structures is essential for data pre-processing, handling API payloads, and working with AI models.

---

## Table of Contents

1. [Overview of Core Data Structures](#overview-of-core-data-structures)
2. [Lists (`list`)](#1-lists-list)
3. [Dictionaries (`dict`)](#2-dictionaries-dict)
4. [Tuples (`tuple`)](#3-tuples-tuple)
5. [Sets (`set`)](#4-sets-set)
6. [List Comprehensions](#5-list-comprehensions)
7. [Nested Data Structures for AI Payloads](#6-nested-data-structures-for-ai-payloads)
8. [Data Structure Selection Matrix](#7-data-structure-selection-matrix)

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

### Creating and Accessing Lists

```python
# Create a list of AI models
models = ["gpt-4o", "gemini-1.5-pro", "claude-3-5-sonnet"]

# Access by index (0-based)
first_model = models[0]  # "gpt-4o"
last_model = models[-1]  # "claude-3-5-sonnet"

# Slicing lists [start:stop]
sub_list = models[0:2]  # ["gpt-4o", "gemini-1.5-pro"]
```

### Modifying Lists

```python
# Append item to the end
models.append("llama-3")

# Insert item at specific index
models.insert(1, "mistral-large")

# Remove item by value
models.remove("gpt-4o")

# Remove item by index (returns removed item)
popped_model = models.pop(0)
```

---

## 2. Dictionaries (`dict`)

Dictionaries store data in key-value pairs. They are vital for representing structured information, JSON responses, and
API parameters in AI applications.

### Creating and Accessing Dictionaries

```python
# Create a dictionary representing an AI model configuration
model_config = {
    "model_name": "gemini-1.5-pro",
    "temperature": 0.7,
    "max_tokens": 2048,
    "stream": True
}

# Access values by key
temp = model_config["temperature"]  # 0.7

# Safe access using .get() with a fallback default value
top_p = model_config.get("top_p", 1.0)  # Returns 1.0 if "top_p" key doesn't exist
```

### Modifying Dictionaries

```python
# Add or update key-value pair
model_config["temperature"] = 0.2
model_config["system_instruction"] = "You are a helpful assistant."

# Iterate over keys and values
for key, value in model_config.items():
    print(f"{key}: {value}")
```

---

## 3. Tuples (`tuple`)

Tuples are ordered, immutable collections. Once created, elements cannot be modified, added, or removed. They are ideal
for fixed configurations and read-only coordinates or dimensions.

### Creating and Using Tuples

```python
# Create a tuple of image dimensions (width, height, channels)
image_shape = (1920, 1080, 3)

# Unpacking tuples
width, height, channels = image_shape
print(f"Resolution: {width}x{height}")
```

> **Why Tuples?** Immutability guarantees that values cannot be accidentally altered elsewhere in execution pipelines.

---

## 4. Sets (`set`)

Sets are unordered collections of unique elements. Duplicate items are automatically eliminated upon creation.

### Creating and Operating on Sets

```python
# Raw list with duplicate tags
raw_tags = ["nlp", "vision", "nlp", "llm", "vision"]

# Convert to set to remove duplicates
unique_tags = set(raw_tags)
# Result: {'nlp', 'vision', 'llm'}

# Set operations
ai_topics = {"llm", "rag", "agents"}
ml_topics = {"regression", "classification", "llm"}

# Intersection (common elements)
overlap = ai_topics.intersection(ml_topics)  # {'llm'}

# Union (combined unique elements)
all_topics = ai_topics.union(ml_topics)
```

---

## 5. List Comprehensions

List comprehensions provide a concise syntax for constructing new lists from existing iterables.

### Syntax Comparison

```python
# Traditional loop approach
prompts = ["hello", "explain python", "summarize text"]
clean_prompts = []
for p in prompts:
    clean_prompts.append(p.strip().title())

# List comprehension approach (Preferred)
clean_prompts = [p.strip().title() for p in prompts]

# List comprehension with filtering
filtered = [p for p in prompts if len(p) > 10]
```

---

## 6. Nested Data Structures for AI Payloads

Modern AI APIs (such as OpenAI, Gemini, or Claude) use nested dictionaries and lists (JSON structure) to manage chat
conversations:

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

# Append a new user query to the history
chat_history.append({
    "role": "user",
    "content": "Give me an example of when to use a tuple."
})

# Access last message content
latest_query = chat_history[-1]["content"]
```

---

## 7. Data Structure Selection Matrix

| Use Case                                          | Best Data Structure | Example                                   |
|---------------------------------------------------|---------------------|-------------------------------------------|
| Sequential list of items that changes dynamically | **List**            | Message history, batch inputs             |
| Key-value lookups, configurations, JSON responses | **Dictionary**      | API request payloads, hyperparameters     |
| Fixed values that must not change                 | **Tuple**           | Image dimensions `(H, W)`, RGB colors     |
| Removing duplicate records, checking membership   | **Set**             | Unique vocabulary terms, deduplicated IDs |
