# Interactive Python Guide

Interactive Python allows you to execute Python code line-by-line or block-by-block and inspect results immediately without re-running an entire script file.

---

## Table of Contents

1. [What Is Interactive Python?](#what-is-interactive-python)
2. [Why It Benefits AI Development](#why-it-benefits-ai-development)
3. [Prerequisites & Setup](#prerequisites--setup)
4. [Configuring VS Code Settings](#configuring-vs-code-settings)
5. [Your First Interactive Session](#your-first-interactive-session)
6. [Key Features & State Persistence](#key-features--state-persistence)

---

## What Is Interactive Python?

Unlike standard script execution where an entire `.py` file runs top-to-bottom, Interactive Python executes designated blocks instantly:

1. Write code in `.py` files cleanly.
2. Select code lines or blocks and press `Shift + Enter`.
3. View output immediately in an adjacent Jupyter Interactive panel.
4. Retain loaded datasets and variables in memory between executions.

---

## Why It Benefits AI Development

In artificial intelligence and data science workflows:

- Data structure shapes and contents require constant inspection.
- Model prompts, pre-processing functions, and transformations undergo rapid iteration.
- Re-loading heavy models or datasets on every script execution is time-prohibitive.

Interactive execution keeps state active in memory, dramatically speeding up experiment cycles.

---

## Prerequisites & Setup

Interactive Python requires the `ipykernel` package inside your virtual environment.

1. Activate your virtual environment:

   ```bash
   source .venv/bin/activate
   ```

2. Install `ipykernel`:

   ```bash
   pip install ipykernel
   ```

---

## Configuring VS Code Settings

Enable selection execution in VS Code:

1. Open VS Code Settings (`Cmd + ,` or `Ctrl + ,`).
2. Search for `execute selection`.
3. Locate **Jupyter > Interactive Window > Text Editor: Execute Selection**.
4. Check the checkbox to enable it.

> **Effect:** Pressing `Shift + Enter` sends selected lines to the Jupyter Interactive window rather than the default terminal panel.

---

## Your First Interactive Session

1. Create a script named `interactive_demo.py`.
2. Add the following Python code:

```python
# Create variables
name = "Python Learner"
print(f"Hello, {name}!")

# Define data
numbers = [1, 2, 3, 4, 5]
print(f"Numbers: {numbers}")

# Perform calculation
total = sum(numbers)
print(f"Total: {total}")
```

3. Place your cursor on line 1 or highlight a block of code.
4. Press `Shift + Enter`.
5. The Interactive window opens on the right side of VS Code, executing the selection and displaying results instantly.

---

## Key Features & State Persistence

### 1. Run Selections On-Demand

Highlight any specific code block and press `Shift + Enter` to re-run only that logic.

### 2. Retain In-Memory State

Variables initialized in previous interactive cells remain accessible to subsequent executions:

```python
# Cell 1: Define initial string
message = "Hello"

# Cell 2: Reference existing variable
print(message + " World!")

# Cell 3: Mutate variable state
message = message.upper()
print(message)
```

Because `message` remains stored in memory, Cell 2 and Cell 3 evaluate seamlessly without needing to re-declare previous lines.
