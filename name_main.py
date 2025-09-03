class UseMe:
    def __init__(self):
        self.name = "UseMe"

    def greet(self):
        return f"Hello from {self.name}!"


if __name__ == "__main__":
    # We could import and use the UseMe class in another module/file without this code ever running.
    # This code will only run if this file is executed directly.
    instance = UseMe()
    print(instance.greet())
