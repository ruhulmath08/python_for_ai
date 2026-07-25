# Code Editor Settings & Setup Guide

Visual Studio Code ([VS Code](https://code.visualstudio.com/download)) is the premier code editor for modern Python development. Popular AI-enhanced editors built on top of VS Code include [Antigravity](https://antigravity.ai/), [Cursor](https://cursor.sh/), and [Windsurf](https://windsurf.dev/).

It is completely free, open-source, and extensible—offering everything needed for professional software and AI development.

---

## Table of Contents

1. [Compatibility with AI Coding Tools](#compatibility-with-ai-coding-tools)
2. [Download VS Code (macOS)](#1-download-vs-code-macos)
3. [First Time Opening](#2-first-time-opening)
4. [Verify Installation](#3-verify-installation)
5. [Install Python Extension](#4-install-python-extension)
6. [Configure Python Execution](#5-configure-python-execution)
7. [Recommended Extensions](#6-recommended-extensions)
8. [Tree Indentation Settings](#7-tree-indentation-settings)
9. [Check Python Detection](#8-check-python-detection)
10. [Creating Projects](#9-creating-projects)
11. [Save as Workspace](#10-save-as-workspace)
12. [Test Your Workspace](#11-test-your-workspace)
13. [Project Structure](#12-project-structure)
14. [Select Python Interpreter](#13-select-python-interpreter)
15. [Run Your Program](#14-run-your-program)

---

## Compatibility with AI Coding Tools

AI-powered editors like **Antigravity**, **Cursor**, and **Windsurf** share VS Code's core architecture. Mastering VS Code keyboard shortcuts, extension setups, and settings applies directly to all these modern AI environments.

---

## 1. Download VS Code (macOS)

1. Navigate to the official [VS Code Download Page](https://code.visualstudio.com/download).
2. Download the macOS build.
3. Open the downloaded `.zip` file.
4. Drag **Visual Studio Code** into your `Applications` folder.
5. *(Optional)* Pin to Dock: Right-click VS Code icon in Dock → **Options** → **Keep in Dock**.

---

## 2. First Time Opening

1. If macOS shows a security warning: *"Visual Studio Code is an app downloaded from the Internet..."*
2. Open **System Settings** > **Privacy & Security**.
3. Scroll down and click **Open Anyway**.

---

## 3. Verify Installation

1. Launch VS Code (`Cmd + Space`, search `Visual Studio Code`).
2. Verify that the **Welcome** screen opens cleanly.

---

## 4. Install Python Extension

1. Click the **Extensions** icon on the left Activity Bar (`Cmd + Shift + X`).
2. Search for `Python`.
3. Select the official **Python extension by Microsoft**.
4. Click **Install**.

---

## 5. Configure Python Execution

Enable directory-scoped execution to avoid relative file path resolution errors:

1. Open Settings (`Cmd + ,`).
2. Search for `Python Terminal Execute In File Dir`.
3. Check the checkbox to enable it.

> **Why this matters:** Ensures scripts resolve local file inputs (e.g., `open('data.csv')`) relative to the script's directory rather than the root workspace folder.

---

## 6. Recommended Extensions

Enhance your Python AI workflow with these official Microsoft extensions:

- **Pylance**: Fast, feature-rich language support, auto-imports, and type checking.
- **Jupyter**: Enables interactive `.ipynb` notebooks and REPL execution blocks.

---

## 7. Tree Indentation Settings

1. Open Settings (`Cmd + ,`).
2. Search for `tree indent`.
3. Increase `Workbench > Tree: Indent` from `8` to `10` pixels for enhanced directory structure visibility.

---

## 8. Check Python Detection

1. Open the Command Palette (`Cmd + Shift + P`).
2. Type `Python: Select Interpreter`.
3. Verify that your system Python installation appears in the list.

---

## 9. Creating Projects

Organize your course work inside a dedicated directory structure:

1. Create a parent folder named `PythonProjects` in your home directory (`~`).
2. Inside `PythonProjects`, create a project folder named `python-for-ai`.
3. In VS Code, go to **File** > **Open Folder** (`Cmd + O`) and select `python-for-ai`.

---

## 10. Save as Workspace

1. In VS Code with `python-for-ai` open, go to **File** > **Save Workspace As...**.
2. Save inside `python-for-ai` as `python-for-ai.code-workspace`.

---

## 11. Test Your Workspace

1. Quit VS Code (`Cmd + Q`).
2. Double-click `python-for-ai.code-workspace`.
3. VS Code will launch with all your project layout and workspace settings restored.

---

## 12. Project Structure

Your project directory layout should match:

```text
PythonProjects/
└── python-for-ai/
    └── python-for-ai.code-workspace
```

---

## 13. Select Python Interpreter

1. Check the bottom status bar in VS Code.
2. If `Select Python Interpreter` appears, click it (or press `Cmd + Shift + P` -> `Python: Select Interpreter`).
3. Select your installed Python binary (or active virtual environment `.venv`).

---

## 14. Run Your Program

You can execute Python files using any of these methods:

- **Method 1 (Run Button):** Click the **Play (▷)** icon in the top-right toolbar.
- **Method 2 (Context Menu):** Right-click inside the editor canvas and select **Run Python File in Terminal**.
- **Method 3 (Keyboard Shortcut):** Press `Cmd + F5` (macOS) or `Ctrl + F5` (Windows/Linux).
