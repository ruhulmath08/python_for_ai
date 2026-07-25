# Python Virtual Environments

A Python Virtual Environment is an isolated workspace created on your computer that allows you to manage specific Python versions and library dependencies independently for each project.

---

## Table of Contents

1. [Why Use Virtual Environments?](#why-use-virtual-environments)
2. [System Python vs Virtual Environments](#system-python-vs-virtual-environments)
3. [Understanding Packages](#understanding-packages)
4. [Creating a Virtual Environment](#creating-a-virtual-environment)
5. [Directory Layout](#directory-layout)
6. [Activating the Virtual Environment](#activating-the-virtual-environment)

---

## Why Use Virtual Environments?

By isolating project dependencies, virtual environments prevent version conflicts between packages required by different applications (for instance, if one project needs an older version of a framework while another requires the latest release). This ensures:

- Global system Python remains clean and untainted.
- Project environments are consistent and reproducible.
- Codebases are safe from breaking dependency updates across projects.

---

## System Python vs Virtual Environments

The base Python installation lives in a global system folder:

- **macOS:** `/Library/Frameworks/Python.framework/Versions/3.13/` (or `/usr/local/bin/python3`)
- **Windows:** `C:\Users\[YourName]\AppData\Local\Programs\Python\Python313\`
- **Linux:** `/usr/bin/python3`

This is your **System Python**—shared globally by system utilities. Virtual environments create isolated copies specifically for your project.

---

## Understanding Packages

**Packages** are third-party, pre-written code libraries created by the developer community. Instead of writing complex functionality from scratch, you import packages such as:

- `requests`: Fetching web content and API endpoints.
- `pandas`: Processing and analyzing structured data tables.
- `openai`: Interacting with AI models and LLMs.

---

## Creating a Virtual Environment

You can create a virtual environment using VS Code or the terminal.

### Method 1: VS Code Command Palette (Recommended)

1. Open your project folder in VS Code.
2. Press `Cmd + Shift + P` (macOS) or `Ctrl + Shift + P` (Windows).
3. Type and select `Python: Create Environment...`.
4. Choose **Venv**.
5. Select your installed Python version.
6. VS Code automatically creates and configures the environment.

### Method 2: Terminal Command

1. Open the integrated terminal (`View > Terminal` or `Ctrl + ~`).
2. Ensure you are in your project root directory.
3. Run the following command:

```bash
python3 -m venv .venv
```

> **Explanation:**
> - `python3 -m venv`: Invokes Python's built-in `venv` module.
> - `.venv`: The target directory name (conventionally prefixed with a dot `.venv`).

---

## Directory Layout

Creating the environment adds a hidden `.venv` directory to your project:

```text
python-for-ai/
├── .venv/                             # Virtual environment directory (isolated dependencies)
├── hello.py                           # Python source code
└── python-for-ai.code-workspace       # Workspace configuration
```

### What `.venv` Contains

- A dedicated Python executable link.
- A local `site-packages/` directory for installed packages.
- Activation scripts for various shell environments.

---

## Activating the Virtual Environment

### Automatic Activation in VS Code

1. Press `Cmd + Shift + P` (macOS) or `Ctrl + Shift + P` (Windows).
2. Type and select `Python: Select Interpreter`.
3. Choose the option containing `.venv` (e.g., `./.venv/bin/python`).
4. Opening new terminal windows in VS Code will now automatically activate the environment.

### Manual Activation via Terminal

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows (Command Prompt):**

```cmd
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

Once activated, your terminal prompt will display the `(.venv)` prefix:

```bash
(.venv) user@macbook python-for-ai %
```