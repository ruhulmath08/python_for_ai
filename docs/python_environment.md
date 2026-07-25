# Python Virtual environments

A Python Virtual Environment is an isolated workspace created on your computer that allows you to manage specific Python
versions and library dependencies for each of your projects independently. By separating these dependencies, it prevents
conflicts between different versions of packages required by different applications (for instance, if one project needs
an older version of a framework while another requires the latest release). This ensures that your global system
installation remains clean and that your development environment is consistent, easily reproducible, and safe from
unexpected breaking changes across your codebases.

Remember when we installed Python? That installation lives in a specific folder on your computer:

- **Windows:** C:\Users\[YourName]\AppData\Local\Programs\Python\Python313\
- **macOS:** /Library/Frameworks/Python.framework/Versions/3.13/
- **Linux:** /usr/bin/python3

This is your “system Python” - it’s shared by everything on your computer.

## What are virtual environments?

A virtual environment is like a private copy of Python for each project. Think of it as:

- A separate folder for each project
- Its own Python installation
- Its own place to install packages
- Complete isolation from other projects

## Understanding packages

Before we continue, let’s understand what packages are:

**Packages** are pre-written code that others have created for us to use. Instead of writing everything from scratch, we
can import these packages. For example:

- `requests` - for downloading web pages
- `pandas` - for working with data
- `openai` - for using AI models

Each package has different versions, and different projects might need different versions.

## Create your first virtual environment

Let’s create one for our `python-for-ai` project. You have two methods:

### Method-1: VS Code command palette (easier)

1. Open your project in VS Code
2. Press `Ctrl/Cmd + Shift + P`
3. Type `Python: Create Environment`
4. Select `Venv`
5. Select your Python installation
6. VS Code creates and activates everything for you!

### Method-2: Terminal command

1. Open the terminal in VS Code (`View > Terminal`)
2. Make sure you’re in your project folder
3. Run this command:

```bash
python3 -m venv .venv
```

4. What this does:

- `python -m venv` - Run Python’s virtual environment module
- `.venv` - The name of the folder to create (convention is to use “.venv” with a dot)

## What just happened?

Look at your project folder - you now have a new `.venv` folder:

```text
python-for-ai/
├── .venv/                             # Your virtual environment (hidden folder)
├── hello.py                           # Your code
└── python-for-ai.code-workspace       # Your workspace
```

## This `.venv` folder contains:

- A copy of Python
- A place to install packages
- Scripts to activate/deactivate

## Activate your virtual environment

VS Code makes activation super easy:

1. Press `Ctrl/Cmd + Shift + P` to open Command Palette
2. Type `Python: Select Interpreter`
3. Choose the one that says `.venv` (it will show the full path like ./.venv/bin/python)
4. That’s it! VS Code automatically activates it for you

## If you want to activate manually from the terminal

On macOS and Linux:

```bash
source .venv/bin/activate
```

You’ll know it’s working when you see `(.venv)` in your terminal: