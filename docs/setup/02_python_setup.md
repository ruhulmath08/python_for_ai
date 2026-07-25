# Python Setup Guide

This guide walks you through checking, downloading, installing, and testing Python on macOS.

---

## Table of Contents

1. [Check Existing Version](#1-check-existing-version)
2. [Download Python](#2-download-python)
3. [Install Python](#3-install-python)
4. [Verify Installation](#4-verify-installation)
5. [Test Python](#5-test-python)

---

## 1. Check Existing Version

macOS comes with a default Python installation. Open your Terminal and check your current version:

```bash
python3 --version
```

Example output:
```text
Python 3.12.5
```

---

## 2. Download Python

1. Go to the official [Python Downloads](https://www.python.org/downloads/) page.
2. The website automatically detects macOS and presents the latest release installer.
3. Click **Download Python** to get the `.pkg` installer.

---

## 3. Install Python

1. Open the downloaded `.pkg` file.
2. Click **Continue** through the introduction and license agreement screens.
3. Click **Agree** to accept the license terms.
4. Click **Install** (enter your Mac password when prompted).
5. Wait for the installer to finish.
6. Click **Close** when "The installation was successful" appears.

---

## 4. Verify Installation

Open a **new** Terminal window (required to update environment variables) and verify the version:

```bash
python3 --version
```

Expected output:
```text
Python 3.12.5
```

---

## 5. Test Python

Verify that Python runs correctly in interactive mode:

1. Launch Python in Terminal:

   ```bash
   python3
   ```

2. You will see the Python interactive prompt:

   ```text
   Python 3.12.5 (v3.12.5:ff3bc82f7c9, Aug  7 2024, 05:32:06) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
   Type "help", "copyright", "credits" or "license" for more information.
   >>>
   ```

3. Run a test command:

   ```python
   print("Hello from Python!")
   ```

4. Expected output:

   ```text
   Hello from Python!
   ```

5. Exit the Python REPL:

   ```python
   exit()
   ```
