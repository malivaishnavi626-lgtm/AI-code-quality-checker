
# AI Code Quality Checker

## About
A Python-based project that checks Python files for syntax errors.

## Features
- Checks Python code for syntax errors.
- Displays error messages and line numbers.
- Handles missing files.
- Uses automated testing with unittest.

## Technologies Used
- Python
- Git
- GitHub
- VS Code

## How to Run

Run the checker using:

python -c "from src.checker import check_file; check_file('src/sample.py')"

## Run Tests

python -m unittest discover -s tests -v
Pre-commit hook is configured to run tests automatically