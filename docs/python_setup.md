# Python Setup

macOS includes an older Python version for system use. Let's check what you have:

```bash
python3 --version
Python 3.12.5
```

---

## Download Python

1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. The site will detect you're on macOS and show the latest version.
3. Click the download button to get the `.pkg` installer

---

## Install Python

1. Open the downloaded `.pkg` file
2. The Python installer will open
3. Click “Continue” through the introduction and license screens
4. Click “Agree” to accept the license
5. Click “Install” (you’ll need to enter your Mac password)
6. Wait for installation to complete
7. Click “Close” when you see “The installation was successful”

---

## Verify installation

Open a new Terminal window (important!) and check the version:

```bash
python3 --version
Python 3.12.5
```

You should see the version you just installed. The exact number depends on when you download.

---

## Test Python

Let’s make sure Python works properly:

1. In Terminal, type:

    ```bash
    python3
    ```

2. You’ll see something like:

    ```bash
    Python 3.12.5 (v3.12.5:ff3bc82f7c9, Aug  7 2024, 05:32:06) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
    Type "help", "copyright", "credits" or "license" for more information.
    >>> 
    ```

3. Try your first Python command:

    ```bash
    print("Hello from Python!")
    ```

4. Press Enter and you should see:

    ```bash
    Hello from Python!
    ```

5. To exit Python, type:

    ```bash
    exit()
    ```

    and press Enter.
