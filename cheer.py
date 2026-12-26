def cheer(name):
    if not isinstance(name, str):
        raise TypeError("name must be a str")
    return f"Go, {name}!"
