"""
Number Base Converter Script

This script provides a single function to convert decimal numbers to binary and vice versa.
"""

import argparse

def convert_base(number: int, base: int) -> str:
    """
    Convert a number from one base to another.

    Args:
        number (int): The number to be converted.
        base (int): The target base.

    Returns:
        str: The converted number as a string.

    Raises:
        ValueError: If the base is not in the range 2-36.
    """
    if not isinstance(number, int) or not isinstance(base, int):
        raise TypeError("Both number and base must be integers.")
    if base < 2 or base > 36:
        raise ValueError("Base must be between 2 and 36.")

    # Convert to string in the target base
    converted = ""
    while number > 0:
        digit = number % base
        if digit < 10:
            converted = str(digit) + converted
        else:
            converted = chr(ord('A') + digit - 10) + converted
        number //= base

    return converted


def main() -> None:
    """
    Main entry point for the script.
    """
    parser = argparse.ArgumentParser(description="Number Base Converter")
    parser.add_argument("-d", "--decimal", type=int, help="Decimal number to convert")
    parser.add_argument("-b", "--base", type=int, default=2, help="Target base (default: 2)")
    args = parser.parse_args()

    if args.decimal is not None:
        try:
            result = convert_base(args.decimal, args.base)
            print(f"{args.decimal} in decimal is {result} in {args.base}")
        except Exception as e:
            print(f"Error: {e}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()