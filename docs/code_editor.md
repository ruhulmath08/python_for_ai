# Code editor settings

Visual Studio Code [VS Code](https://code.visualstudio.com/download) is the most popular code editor for Python
development right now, including popular forks like [Antigravity](https://antigravity.ai/) (best AI-powered
editor), [Cursor](https://cursor.sh/) (best for AI coding) and [Windsurf](https://windsurf.dev/) (best code editor for
AI).

It’s completely free and gives you everything you need to write professional Python code. No limitations, no trial
periods, just a powerful tool that millions of developers use every day.

## Works with AI coding tools

If you’ve heard about AI-powered coding assistants like `Antigravity`, `Cursor`, and `Windsurf`, here’s something
important: they’re actually built on VS Code.

Everything you learn in VS Code transfers directly to these tools. Same interface, same shortcuts, same extensions.
You’re learning a skill that works everywhere.

## This file includes

1. Download VS Code (macOS)
2. First time opening
3. Verify installation
4. Install Python extension
5. Configure Python execution
6. Additional recommended extensions
7. Tree indentation
8. Check Python detection
9. Creating projects
10. Save as workspace
11. Test your workspace
12. Project structure
13. Select Python interpreter
14. Run your program

## 1. Download VS Code (macOS)

1. Go to the [VS Code download page](https://code.visualstudio.com/download).
2. Click the download button (it detects macOS automatically)
3. Wait for the download to complete and open the downloaded .zip file
4. Drag `Visual Studio Code` to your `Applications` folder
5. Optional but recommended:
    - Right-click VS Code in Applications
    - Select `Options` → `Keep in Dock`

## 2. First time opening

1. You might see "Visual Studio Code is from an unidentified developer"
2. Go to `System Preferences` > `Security & Privacy`
3. Click `Open Anyway`

## 3. Verify installation

Once installed, let’s make sure VS Code is working:

1. Open VS Code:
    - Windows: Search “Visual Studio Code” in Start menu
    - macOS: Find it in Applications or press Cmd + Space and search
    - Linux: Type code in terminal or find it in your applications menu
2. You should see the Welcome tab
3. The interface should look clean and modern

## 4. Install Python extension

VS Code needs the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) to work
properly with Python files:

1. Click the Extensions icon in the left sidebar (it looks like 4 squares)
2. Search for “Python”
3. Find the one by `Microsoft` (it has millions of downloads)
4. Click `Install`
5. Wait for installation to complete

## 5. Configure Python execution

After installing the Python extension, enable this important setting:

1. Open Settings (`Ctrl/Cmd + ,`)
2. Search for `Python Terminal Execute In File Dir`
3. Check the box to enable it

**What this does:** When you run a Python file, VS Code will execute it from the file’s directory instead of your
workspace root.

**Why I recommend it:** This prevents common path-related errors. For example, if your script reads a file with
`open('data.csv')`, it will look for the file in the same folder as your script, which is usually what you want. Without
this setting, it would look in your project root instead, causing “file not found” errors.

## 6. Additional recommended extensions

While VS Code works great with just the `Python extension`, here are a few more I recommend:

- **Pylance**
    - Search for [Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance) by Microsoft
    - Provides even better code completion and error detection
    - Works alongside the Python extension

- **Jupyter**
    - Search for [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter) by Microsoft
    - Enables interactive Python mode (we’ll use this later)
    - Essential for data science and AI work

## 7. Tree indentation

1. Open `Settings`
2. Search for `tree indent`
3. Change from 8 to 10 for clearer folder structure

## 8. Check Python detection

After setting up VS Code:

1. Press `Ctrl + Shift + P` (Windows/Linux) or `Cmd + Shift + P` (macOS)
2. Type `Python: Select Interpreter`
3. You should see your Python installation listed
4. If not, we’ll fix this in the next section

## 9. Creating projects

Organize your Python projects in VS Code. Before we start coding, let’s create a dedicated place for all your Python
projects.

1. Create a main folder
    - Windows: Create a folder called PythonProjects in your Documents
    - macOS: Create a folder called PythonProjects in your home directory
    - Linux: Create a folder called PythonProjects in your home directory

2. Create your first project folder:
    - Inside your PythonProjects folder, create a new folder called python-for-ai (all lowercase)
    - This will be our learning project for this course

3. Open folder in VS Code
    - Open `VS Code`
    - Click `File` > `Open Folder` (or press Ctrl/Cmd + O)
    - Navigate to your `python-for-ai` folder
    - Click `Select Folder` (Windows) or `Open` (Mac/Linux)

## 10. Save as workspace

A workspace saves your project settings and makes it easy to return to your project later.

1. With your `python-for-ai` folder open, click `File` > `Save Workspace As…`
2. Save it in the same `python-for-ai` folder
3. Name it `python-for-ai.code-workspace`
4. Click `Save`

## 11. Test your workspace

Let’s make sure the workspace works:

1. Close VS Code completely
2. Go to your `python-for-ai` folder
3. Double-click the `python-for-ai.code-workspace` file
4. VS Code opens with your project ready!

## 12. Project structure

Your folder should now look like this:

```text
PythonProjects/
└── python-for-ai/
    └── python-for-ai.code-workspace
```

## 13. Select Python interpreter

Before running your code, make sure VS Code is using the right Python:

1. Look in the bottom-right corner of `VS Code`
2. You should see something like `Python 3.x.x`
3. If not, click the area that says `Select Python Interpreter`
4. Choose the Python version you installed earlier

## 14. Run your program

There are three ways to run your Python code:

### Method 1: Run button (easiest)

1. Click the triangle “Run” button in the top-right corner
2. Or select the down arrow next to it and select “Run Python File”

### Method 2: Right-click menu

3. Right-click anywhere in your code
4. Select “Run Python File in Terminal”

### Method 3: Keyboard shortcut

Press Ctrl + F5 (Windows/Linux) or Cmd + F5 (macOS)
