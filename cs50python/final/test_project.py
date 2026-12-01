import string
import pytest
from project import (
    build_character_pool,
    generate_password,
    get_length,
    get_yes_no,
)


def test_build_character_pool():
    lower_only = build_character_pool(False, False, False)
    assert lower_only == string.ascii_lowercase

    with_digits = build_character_pool(False, True, False)
    assert string.ascii_lowercase in with_digits
    assert string.digits in with_digits
    assert string.ascii_uppercase not in with_digits

    full_pool = build_character_pool(True, True, True)
    assert string.ascii_uppercase in full_pool
    assert "!" in full_pool


def test_generate_password():
    pool = build_character_pool(True, True, True)
    password = generate_password(12, pool)
    assert len(password) == 12
    assert all(ch in pool for ch in password)

    with pytest.raises(ValueError):
        generate_password(2, pool)

    with pytest.raises(ValueError):
        generate_password(8, "")


def test_get_length(monkeypatch):
    inputs = iter(["abc", "2", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert get_length("Length: ") == 10


def test_get_yes_no(monkeypatch):
    inputs = iter(["maybe", "YES"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert get_yes_no("Include symbols? ") is True

    inputs_no = iter(["n"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs_no))
    assert get_yes_no("Include symbols? ") is False
