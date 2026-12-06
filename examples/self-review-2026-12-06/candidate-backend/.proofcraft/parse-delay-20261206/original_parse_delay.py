def parse_delay(value):
    """Return a configured delay in seconds."""
    if value is None:
        return 0
    return max(0, int(value))
