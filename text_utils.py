"""
text_utils.py

Utility functions for working with text and numeric values.

This module provides helper functions for normalizing text,
counting words, checking palindromes, and safely classifying
floating point values.

The functions are documented using clear docstrings in a style
compatible with Python documentation conventions.

Functions:
    normalize_text(text)
    count_words(text)
    is_palindrome(text)
    safe_divide(a, b)
    classify_float(value)
"""

from __future__ import annotations

import math
import re
import unicodedata


def normalize_text(text: str) -> str:
    """
    Normalize a text string.

    The function:
    - converts text to lowercase
    - trims leading and trailing whitespace
    - collapses multiple spaces into one
    - normalizes Unicode characters using NFKC form

    :param text: Input text to normalize.
    :type text: str
    :return: Normalized text.
    :rtype: str
    :raises TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    normalized = unicodedata.normalize("NFKC", text)
    normalized = normalized.strip().lower()
    normalized = re.sub(r"\s+", " ", normalized)
    return normalized


def count_words(text: str) -> int:
    """
    Count words in a text string.

    The function normalizes the text first and then splits the text
    by whitespace. Empty strings return zero.

    :param text: Input text.
    :type text: str
    :return: Number of words found in the text.
    :rtype: int
    :raises TypeError: If text is not a string.
    """
    normalized = normalize_text(text)

    if not normalized:
        return 0

    return len(normalized.split())


def is_palindrome(text: str) -> bool:
    """
    Check whether a text is a palindrome.

    This function ignores:
    - spaces
    - punctuation
    - letter case

    Unicode letters and numbers are preserved, so the function
    works with non-Latin scripts as well.

    :param text: Input text.
    :type text: str
    :return: True if the cleaned text is a palindrome, else False.
    :rtype: bool
    :raises TypeError: If text is not a string.
    """
    normalized = normalize_text(text)
    cleaned = "".join(char for char in normalized if char.isalnum())
    return cleaned == cleaned[::-1]


def safe_divide(a: float, b: float) -> float:
    """
    Safely divide two numeric values.

    :param a: Numerator.
    :type a: float
    :param b: Denominator.
    :type b: float
    :return: Result of division.
    :rtype: float
    :raises ZeroDivisionError: If b is zero.
    :raises TypeError: If a or b is not an int or float.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("a and b must be numeric")

    if b == 0:
        raise ZeroDivisionError("division by zero")

    return a / b


def classify_float(value: float) -> str:
    """
    Classify a floating point value.

    Possible return values are:
    - "nan"
    - "positive_infinity"
    - "negative_infinity"
    - "positive"
    - "negative"
    - "zero"

    :param value: Floating point value to classify.
    :type value: float
    :return: Classification string.
    :rtype: str
    :raises TypeError: If value is not numeric.
    """
    if not isinstance(value, (int, float)):
        raise TypeError("value must be numeric")

    if math.isnan(value):
        return "nan"

    if math.isinf(value):
        if value > 0:
            return "positive_infinity"
        return "negative_infinity"

    if value > 0:
        return "positive"
    if value < 0:
        return "negative"
    return "zero"