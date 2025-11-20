import random

# Generate random even number between 2 and 20
def get_random_even():
    return random.choice([2, 4, 6, 8, 10, 12, 14, 16, 18, 20])


# Print grid with optional highlighting
def print_grid(grid, highlight_num=None):
    n = len(grid)
    count = 0

    # Column headers
    print("    ", end="")
    for i in range(n):
        print(f"{i:02d}", end=" ")
    print()

    # Top border
    print("   +" + "---" * n + "+")

    # Rows
    for i in range(n):
        print(f"{i:02d} | ", end="")
        for j in range(n):
            val = grid[i][j]
            if val == highlight_num:
                print(f"[{val:02d}]", end=" ")
                count += 1
            else:
                print(f"{val:02d} ", end=" ")
        print("|")

    # Bottom border
    print("   +" + "---" * n + "+")
    return count


# Main program
def main():
    # Step 1: Input grid size
    while True:
        try:
            n = int(input("Enter array size (for NxN array): "))
            if n > 1:
                break
            print("Please enter a number greater than 1.")
        except:
            print("Invalid input! Enter a valid integer.")
    
    # Generate grid
    grid = [[get_random_even() for _ in range(n)] for _ in range(n)]

    print("\nGenerated 2D array:\n")
    print_grid(grid)

    # Step 2: Highlight number input
    while True:
        try:
            x = int(input("\nEnter a number to highlight (even number 2–20): "))
            if x in range(2, 21) and x % 2 == 0:
                break
            print("Please enter an even number between 2 and 20.")
        except:
            print("Invalid input!")

    print(f"\nArray with {x} highlighted:\n")
    count = print_grid(grid, x)

    print(f"\nNumber {x} appeared {count} time(s)")


# Run program
if _name_ == "_main_":
    main()