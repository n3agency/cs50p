import random
import string


def main():
    length = get_length("Password length: ")
    use_upper = get_yes_no("Include uppercase letters? (y/n): ")
    use_digits = get_yes_no("Include digits? (y/n): ")
    use_symbols = get_yes_no("Include symbols? (y/n): ")

    pool = build_character_pool(use_upper, use_digits, use_symbols)
    password = generate_password(length, pool)
    print(f"Generated password: {password}")


def get_length(prompt: str) -> int:
    while True:
        try:
            length = int(input(prompt))
            if length < 4:
                print("Length must be at least 4.")
                continue
            return length
        except ValueError:
            print("Please enter a valid whole number.")


def get_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


def build_character_pool(
    use_upper: bool = True, use_digits: bool = True, use_symbols: bool = True
) -> str:
    pool = string.ascii_lowercase
    if use_upper:
        pool += string.ascii_uppercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += "!@#$%^&*()-_=+"
    return pool


def generate_password(length: int, pool: str) -> str:
    if length < 4:
        raise ValueError("Password length must be at least 4")
    if not pool:
        raise ValueError("Character pool cannot be empty")
    return "".join(random.choice(pool) for _ in range(length))


if __name__ == "__main__":
    main()
