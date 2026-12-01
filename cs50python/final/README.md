# Password Generator

#### Video Demo: <URL HERE>

#### Description:

Password Generator is a command-line interface (CLI) application written in Python for CS50's Introduction to Programming with Python (CS50P). It generates customizable, randomized passwords directly inside the terminal based on user preferences for password length and character categories. The application relies solely on the Python standard library (`random` and `string`) for core logic, while using `pytest` for automated unit testing.

Weak, reused, or predictable passwords remain one of the most common security risks for everyday online accounts. This project provides a fast, offline utility for generating strong credentials without opening a browser or trusting third-party websites. Users choose their desired password length and decide whether to include uppercase letters, digits, and special symbols, allowing them to balance randomness with site-specific password rules.

## Features

* **Minimum Length Enforcement:** Prompts the user for a whole number and guarantees that the requested password length is at least 4 characters.
* **Input Validation and Error Handling:** Reprompts gracefully when a user enters non-numeric text, numbers below the minimum threshold, or unrecognized yes/no responses.
* **Customizable Character Sets:** Always includes lowercase letters (`a-z`) and optionally includes uppercase letters (`A-Z`), digits (`0-9`), and punctuation symbols (`!@#$%^&*()-_=+`).
* **Modular Function Structure:** Separates user input, character pool assembly, and password generation into top-level functions alongside `main()`.
* **Automated Unit Tests:** Includes a comprehensive `pytest` suite covering both normal behavior and invalid edge cases.

## Project Structure

* `project.py`: Contains the entry point `main()` and four top-level custom functions (`get_length`, `get_yes_no`, `build_character_pool`, and `generate_password`) defined at the same indentation level as `main()` in accordance with CS50P specifications.
* `test_project.py`: Contains `pytest` test functions (`test_build_character_pool`, `test_generate_password`, `test_get_length`, and `test_get_yes_no`) that verify all custom functions using assertions, `pytest.raises`, and `monkeypatch`.
* `requirements.txt`: Lists `pytest` so dependencies can be installed cleanly with `pip install -r requirements.txt`.
* `README.md`: Provides documentation covering the project's purpose, architecture, usage instructions, and design decisions.

## How It Works

When `project.py` executes, `main()` coordinates four distinct steps:

1. **`get_length(prompt)`**: Repeatedly prompts the user until they enter a valid integer greater than or equal to `4`. Non-integer inputs trigger a `ValueError` block that prints a clear error message rather than crashing the program.
2. **`get_yes_no(prompt)`**: Reads user input, trims leading and trailing whitespace, converts text to lowercase, and accepts `"y"` or `"yes"` as `True` and `"n"` or `"no"` as `False`. Any unrecognized input prompts the user to try again.
3. **`build_character_pool(use_upper, use_digits, use_symbols)`**: Initializes the character pool with lowercase ASCII letters (`string.ascii_lowercase`) and conditionally appends uppercase letters (`string.ascii_uppercase`), digits (`string.digits`), and selected special characters (`!@#$%^&*()-_=+`).
4. **`generate_password(length, pool)`**: Validates that `length` is at least `4` and `pool` is non-empty, raising a `ValueError` if either rule is violated. Otherwise, it selects `length` characters at random using `random.choice(pool)` and joins them into the final password string.

## Installation and Usage

Ensure Python 3 is installed, navigate to the project root folder, and install dependencies:

```bash
pip install -r requirements.txt
