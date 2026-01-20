# ThoughtfulAI Package Sorting Challenge

A robotic arm package dispatcher that sorts packages into the correct stack based on their volume and mass.

## 🎯 Objective

Implement a sorting function for a robotic arm in Thoughtful's automation factory that dispatches packages to the correct stack.

## 📋 Rules

### Package Classification

| Condition | Criteria |
|-----------|----------|
| **Bulky** | Volume ≥ 1,000,000 cm³ OR any dimension ≥ 150 cm |
| **Heavy** | Mass ≥ 20 kg |

### Stack Assignment

| Stack | Condition |
|-------|-----------|
| **STANDARD** | Not bulky AND not heavy |
| **SPECIAL** | Bulky OR heavy (but not both) |
| **REJECTED** | Both bulky AND heavy |

## 🚀 Quick Start

### Run the Solution

```python
from sort import sort

# Standard package (small and light)
result = sort(10, 10, 10, 5)  # Returns: "STANDARD"

# Special package (heavy only)
result = sort(10, 10, 10, 25)  # Returns: "SPECIAL"

# Special package (bulky only)
result = sort(150, 10, 10, 5)  # Returns: "SPECIAL"

# Rejected package (heavy and bulky)
result = sort(150, 100, 100, 25)  # Returns: "REJECTED"
```

### Run Tests

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest test_sort.py -v

# Run with coverage (optional)
pytest test_sort.py -v --cov=sort
```

## 📁 Project Structure

```
.
├── sort.py           # Main sorting function
├── test_sort.py      # Comprehensive test suite
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## ✅ Test Coverage

The test suite covers:
- Standard packages (small and light)
- Special packages (heavy only, bulky only)
- Rejected packages (both heavy and bulky)
- Edge cases (exact thresholds, floats, large numbers)
- Input validation (zero/negative values raise ValueError)

## 📝 Function Signature

```python
def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Args:
        width: Package width in centimeters (must be positive)
        height: Package height in centimeters (must be positive)
        length: Package length in centimeters (must be positive)
        mass: Package mass in kilograms (must be positive)

    Returns:
        "STANDARD", "SPECIAL", or "REJECTED"

    Raises:
        ValueError: If any dimension or mass is zero or negative
    """
```

## 👤 Author

Durga Prasad
