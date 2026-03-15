"""
Unit tests for text_utils.py.

These tests cover both normal and edge-case inputs, including:
- empty strings
- very long strings
- Unicode input such as Chinese and Arabic characters
- invalid input types
- infinity and NaN floating point values
"""

import math

import pytest

from text_utils import (
    classify_float,
    count_words,
    is_palindrome,
    normalize_text,
    safe_divide,
)


def test_normalize_text_basic():
    """Test basic normalization of whitespace and case."""
    assert normalize_text("  Hello   World  ") == "hello world"


def test_normalize_text_unicode():
    """Test normalization with Unicode characters."""
    assert normalize_text("  مرحبا   بالعالم  ") == "مرحبا بالعالم"
    assert normalize_text("  你好   世界  ") == "你好 世界"


def test_normalize_text_type_error():
    """Test that non-string input raises TypeError."""
    with pytest.raises(TypeError):
        normalize_text(123)


def test_count_words_basic():
    """Test word counting with a normal sentence."""
    assert count_words("Hello world from Python") == 4


def test_count_words_empty():
    """Test that an empty string returns zero words."""
    assert count_words("") == 0
    assert count_words("     ") == 0


def test_count_words_unicode():
    """Test word counting with Arabic and Chinese text."""
    assert count_words("مرحبا بالعالم") == 2
    assert count_words("你好 世界") == 2


def test_count_words_very_long_string():
    """Test word counting with a very long input string."""
    long_text = "word " * 10000
    assert count_words(long_text) == 10000


def test_is_palindrome_basic_true():
    """Test a known palindrome phrase."""
    assert is_palindrome("Never odd or even") is True


def test_is_palindrome_basic_false():
    """Test a non-palindrome phrase."""
    assert is_palindrome("Python is fun") is False


def test_is_palindrome_with_punctuation():
    """Test palindrome logic while ignoring punctuation."""
    assert is_palindrome("A man, a plan, a canal: Panama!") is True


def test_is_palindrome_unicode_arabic():
    """Test palindrome with Arabic characters."""
    assert is_palindrome("توت") is True


def test_is_palindrome_unicode_chinese():
    """Test palindrome with Chinese characters."""
    assert is_palindrome("上海自来水来自海上") is True


def test_is_palindrome_empty_string():
    """Test empty string as palindrome."""
    assert is_palindrome("") is True


def test_safe_divide_basic():
    """Test normal division."""
    assert safe_divide(10, 2) == 5


def test_safe_divide_float_result():
    """Test division returning a float result."""
    assert safe_divide(7, 2) == 3.5


def test_safe_divide_zero_division():
    """Test division by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        safe_divide(5, 0)


def test_safe_divide_type_error():
    """Test invalid types raise TypeError."""
    with pytest.raises(TypeError):
        safe_divide("10", 2)


def test_safe_divide_positive_infinity():
    """Test division involving positive infinity."""
    result = safe_divide(math.inf, 2)
    assert math.isinf(result)
    assert result > 0


def test_safe_divide_negative_infinity():
    """Test division involving negative infinity."""
    result = safe_divide(-math.inf, 2)
    assert math.isinf(result)
    assert result < 0


def test_classify_float_positive():
    """Test positive float classification."""
    assert classify_float(1.5) == "positive"


def test_classify_float_negative():
    """Test negative float classification."""
    assert classify_float(-2.5) == "negative"


def test_classify_float_zero():
    """Test zero classification."""
    assert classify_float(0.0) == "zero"


def test_classify_float_positive_infinity():
    """Test positive infinity classification."""
    assert classify_float(math.inf) == "positive_infinity"


def test_classify_float_negative_infinity():
    """Test negative infinity classification."""
    assert classify_float(-math.inf) == "negative_infinity"


def test_classify_float_nan():
    """Test NaN classification."""
    assert classify_float(math.nan) == "nan"


def test_classify_float_type_error():
    """Test invalid type raises TypeError."""
    with pytest.raises(TypeError):
        classify_float("not a number")