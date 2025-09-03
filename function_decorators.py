def log_args(func):
    def wrapper(*args, **kwargs):
        print("Arguments:", args, kwargs)
        return func(*args, **kwargs)

    return wrapper


@log_args
def add(a, b):
    return a + b


print(add(3, 5))
