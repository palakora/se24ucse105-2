class Agent:
    def __init__(self, name: str) -> None:
        self.name = name

    def run(self) -> str:
        return f"Agent '{self.name}' is running."
