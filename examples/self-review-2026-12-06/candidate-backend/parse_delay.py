def parse_delay(value):
    """Return an integer delay from 0 through 3600 seconds.

    None means zero. Strings may contain ASCII decimal digits with surrounding
    whitespace. Invalid or out-of-range strings raise ValueError; other types
    raise TypeError.
    """
    if value is None:
        return 0
    if not isinstance(value, str):
        raise TypeError("delay must be a string or None")

    digits = value.strip()
    if not digits or not digits.isascii() or not digits.isdecimal():
        raise ValueError("delay must contain only ASCII decimal digits")

    # Remove zero prefixes before conversion, including arbitrarily long ones.
    digits = digits.lstrip("0") or "0"
    if len(digits) > 4:
        raise ValueError("delay must be between 0 and 3600 seconds")
    delay = int(digits)
    if delay > 3600:
        raise ValueError("delay must be between 0 and 3600 seconds")
    return delay
