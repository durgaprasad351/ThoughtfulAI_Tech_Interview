"""Tests for the package sorting function."""

import pytest
from sort import sort


# STANDARD packages tests

def test_small_light_package():
    """Small and light package goes to STANDARD."""
    assert sort(10, 10, 10, 5) == "STANDARD"


def test_medium_package_under_thresholds():
    """Medium package under all thresholds goes to STANDARD."""
    assert sort(50, 50, 50, 19) == "STANDARD"


def test_just_under_volume_threshold():
    """Package just under volume threshold goes to STANDARD."""
    assert sort(99, 100, 100, 10) == "STANDARD"  # 990,000 cm³


def test_just_under_dimension_threshold():
    """Package with dimensions just under 150cm goes to STANDARD."""
    assert sort(149, 50, 50, 19) == "STANDARD"  # 372,500 cm³


# SPECIAL packages tests

def test_heavy_only():
    """Heavy but not bulky package goes to SPECIAL."""
    assert sort(10, 10, 10, 20) == "SPECIAL"


def test_very_heavy():
    """Very heavy package goes to SPECIAL."""
    assert sort(10, 10, 10, 100) == "SPECIAL"


def test_bulky_by_volume():
    """Package bulky by volume (not heavy) goes to SPECIAL."""
    assert sort(100, 100, 100, 10) == "SPECIAL"  # 1,000,000 cm³


def test_bulky_by_single_dimension_width():
    """Package with width >= 150cm goes to SPECIAL."""
    assert sort(150, 10, 10, 5) == "SPECIAL"


def test_bulky_by_single_dimension_height():
    """Package with height >= 150cm goes to SPECIAL."""
    assert sort(10, 150, 10, 5) == "SPECIAL"


def test_bulky_by_single_dimension_length():
    """Package with length >= 150cm goes to SPECIAL."""
    assert sort(10, 10, 150, 5) == "SPECIAL"


def test_bulky_dimension_over_150():
    """Package with dimension over 150cm goes to SPECIAL."""
    assert sort(200, 10, 10, 5) == "SPECIAL"


# REJECTED packages tests

def test_heavy_and_bulky_by_volume():
    """Package that is heavy and bulky by volume is REJECTED."""
    assert sort(100, 100, 100, 20) == "REJECTED"


def test_heavy_and_bulky_by_dimension():
    """Package that is heavy and bulky by dimension is REJECTED."""
    assert sort(150, 10, 10, 20) == "REJECTED"


def test_very_heavy_and_very_bulky():
    """Very heavy and very bulky package is REJECTED."""
    assert sort(200, 200, 200, 100) == "REJECTED"


def test_exactly_at_both_thresholds():
    """Package exactly at both thresholds is REJECTED."""
    assert sort(100, 100, 100, 20) == "REJECTED"  # 1,000,000 cm³ and 20 kg


# Edge cases tests

def test_zero_dimensions():
    """Package with zero dimensions raises ValueError."""
    with pytest.raises(ValueError):
        sort(0, 0, 0, 0)


def test_zero_mass():
    """Package with zero mass raises ValueError."""
    with pytest.raises(ValueError):
        sort(10, 10, 10, 0)


def test_negative_dimension():
    """Package with negative dimension raises ValueError."""
    with pytest.raises(ValueError):
        sort(-10, 10, 10, 5)


def test_exactly_volume_threshold():
    """Package exactly at volume threshold is BULKY -> SPECIAL."""
    assert sort(100, 100, 100, 19) == "SPECIAL"


def test_exactly_mass_threshold():
    """Package exactly at mass threshold is HEAVY -> SPECIAL."""
    assert sort(10, 10, 10, 20) == "SPECIAL"


def test_exactly_dimension_threshold():
    """Package exactly at dimension threshold is BULKY -> SPECIAL."""
    assert sort(150, 1, 1, 1) == "SPECIAL"


def test_float_values():
    """Function handles float values correctly."""
    assert sort(10.5, 10.5, 10.5, 5.5) == "STANDARD"


def test_large_numbers():
    """Function handles large numbers correctly."""
    assert sort(1000, 1000, 1000, 1000) == "REJECTED"
