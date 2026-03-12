from memory_block import MemoryBlock


class MemoryPool:

    def __init__(self, size):
        self.size = size
        self.blocks = [MemoryBlock(0, size, True)]

    def show_memory(self):

        print("\nMemory Layout:")

        for block in self.blocks:
            print(block)