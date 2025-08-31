class Process:
    def __init__(self, name: str, burst: int, may_block: bool):
        self.name = name
        self.total_burst = int(burst)
        self.remaining = int(burst)
        self.may_block = bool(may_block)

    def __repr__(self):
        return f"{self.name}({self.remaining}/{self.total_burst}){'*' if self.may_block else ''}"
