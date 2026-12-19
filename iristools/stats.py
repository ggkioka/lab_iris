def petal_size(petal_length):
    """return the label per size"""
    if petal_length < 2:
        return "small"
    elif petal_length < 5:
        return "medium"
    else:
        return "large"