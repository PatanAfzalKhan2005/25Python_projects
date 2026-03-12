class MemoryBlock:

    def __init__(self, start, size, free=True):
        self.start = start
        self.size = size
        self.free = free

    def __repr__(self):
        status = "Free" if self.free else "Used"
        return f"[Start:{self.start} Size:{self.size} {status}]"