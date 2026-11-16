def to_float_or_none(value):
    """Convert text to a float; return None if it is not a number."""
    try:
        return float(str(value).strip())
    except ValueError:
        return None
