def farewell(name):
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    return f"Goodbye, {name}!"
