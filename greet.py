def greet(name):
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    return f"Hello, {name}!"
