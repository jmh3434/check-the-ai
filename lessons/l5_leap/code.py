def is_leap_year(year):
    """Return True if the year is a leap year."""
    return year % 4 == 0


def test_is_leap_year():
    assert is_leap_year(2024) is True
    assert is_leap_year(2023) is False
    assert is_leap_year(2020) is True
