# Packages and pip

One of Python’s superpowers is its massive collection of packages. Instead of writing everything from scratch, you can
use code that others have already written, tested, and shared.

## What are packages?

Packages are collections of Python code that solve specific problems:

1. `requests` - Download web pages and data
2. `pandas` - Work with spreadsheets and data
3. `numpy` - Fast mathematical operations
4. `openai` - Connect to AI models
5. `beautifulsoup4` - Extract data from websites

Each package is like a toolbox with specialized tools for a specific job.

## pip

In programming, PIP stands for "Pip Installs Packages". It is the official tool used to install, update, and manage
third-party software libraries and dependencies that are not included in the standard Python library. It connects to the
global Python Package Index (PyPI).

1. Downloads packages from the internet
2. Installs them in your environment
3. Manages versions and dependencies

## Install your first package

Let’s install the requests package:

```bash
pip install requests
```

## What just happened?

No magic here! When you ran pip install requests, here’s what happened:

1. **pip connected to PyPI** (Python Package Index) - a huge website where developers share their code
2. **Downloaded the requests package** - just a bunch of Python files that someone else wrote
3. **Saved it in your .venv folder** - specifically in `.venv/lib/python3.x/site-packages/`

That’s it! You just downloaded someone else’s Python code and saved it in your project. Now you can use their code as if
you wrote it yourself.

## Using installed packages

Now you can use this package in your Python code:

```python
import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200
```

Without the requests package, downloading web data would require dozens of lines of complex code. With it, it’s just two
lines!

## See what’s installed

To check which packages you have:

```bash
pip list
```

You’ll see output like:

```text
Package        Version
-------------- ---------
click          8.1.7
pip            23.3.1
requests       2.31.0
setuptools     68.2.2
```

## Update a package

To keep packages updated:

```bash
pip install --upgrade requests
```

## Uninstall a package

Made a mistake or no longer need something?

```bash
pip uninstall requests
```

## Install specific versions

Sometimes you need a specific version of a package:

```bash
# Install exact version
pip install requests==2.30.0

# Install minimum version
pip install requests>=2.28.0

# Install compatible version
pip install requests~=2.31.0
```

