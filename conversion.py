def characteristic(num_string):
    """
    Extracts the characteristic (integer part) from a number string.
    
    Returns:
        tuple: (bool, int)
    """
    if not isinstance(num_string, str) or not num_string:
        return (False, 0)

    s = num_string.strip()

    # Handle sign
    sign = 1
    if s[0] in "+-":
        if s[0] == "-":
            sign = -1
        s = s[1:]

    # Validate format
    if s.count(".") > 1:
        return (False, 0)

    parts = s.split(".")
    int_part = parts[0] if parts[0] else "0"

    if not int_part.isdigit():
        return (False, 0)

    return (True, sign * int(int_part))


def mantissa(num_string):
    """
    Extracts the mantissa (fractional part) from a number string.
    
    Returns:
        tuple: (bool, int, int)
    """
    if not isinstance(num_string, str) or not num_string:
        return (False, 0, 0)

    s = num_string.strip()

    # Handle sign
    if s[0] in "+-":
        s = s[1:]

    if s.count(".") > 1:
        return (False, 0, 0)

    parts = s.split(".")

    # No fractional part
    if len(parts) == 1:
        return (True, 0, 1)

    frac_part = parts[1]

    if frac_part and not frac_part.isdigit():
        return (False, 0, 0)

    numerator = int(frac_part) if frac_part else 0
    denominator = 10 ** len(frac_part) if frac_part else 1

    return (True, numerator, denominator)