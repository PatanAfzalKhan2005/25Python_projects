from memory_block import MemoryBlock


class MemoryAllocator:

    def __init__(self, pool):
        self.pool = pool

    def malloc(self, size):

        for block in self.pool.blocks:

            if block.free and block.size >= size:

                allocated = MemoryBlock(block.start, size, False)

                remaining_size = block.size - size

                block.start += size
                block.size = remaining_size

                if remaining_size == 0:
                    self.pool.blocks.remove(block)

                self.pool.blocks.append(allocated)

                print(f"Allocated {size} bytes at {allocated.start}")
                return allocated.start

        print("Memory allocation failed")
        return None


    def free(self, address):

        for block in self.pool.blocks:

            if block.start == address and not block.free:

                block.free = True
                print(f"Freed memory at {address}")
                return

        print("Invalid free request")