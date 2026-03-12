from memory_pool import MemoryPool
from allocator import MemoryAllocator


pool = MemoryPool(100)
allocator = MemoryAllocator(pool)

while True:

    print("\nCustom Memory Allocator")
    print("1. Allocate memory")
    print("2. Free memory")
    print("3. Show memory")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":

        size = int(input("Enter size: "))
        allocator.malloc(size)

    elif choice == "2":

        addr = int(input("Enter address to free: "))
        allocator.free(addr)

    elif choice == "3":

        pool.show_memory()

    elif choice == "4":
        break