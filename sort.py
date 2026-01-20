"""
This module provides functionality to sort packages into appropriate stacks
based on their dimensions and mass.
"""


def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Dispatch packages to the correct stack based on volume and mass.

    Args:
        width: Package width in centimeters.
        height: Package height in centimeters.
        length: Package length in centimeters.
        mass: Package mass in kilograms.

    Returns:
        Stack name: "STANDARD", "SPECIAL", or "REJECTED".

    Rules:
        - BULKY: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
        - HEAVY: mass >= 20 kg
        - STANDARD: not bulky and not heavy
        - SPECIAL: bulky or heavy (but not both)
        - REJECTED: both bulky and heavy
    """
    if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
        raise ValueError("All dimensions and mass must be positive")
    
    # Calculate volume
    volume = width * height * length

    # Determine if package is bulky
    is_bulky = (
        volume >= 1_000_000
        or width >= 150
        or height >= 150
        or length >= 150
    )

    # Determine if package is heavy
    is_heavy = mass >= 20

    # Dispatch to appropriate stack
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"
