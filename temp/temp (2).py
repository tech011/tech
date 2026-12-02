# 2: Tower of Hanoi

# Aim: 
# To write a recursive Python program that solves the Tower of Hanoi problem for n disks, displays every move 
# and verifies that the minimum number of moves is 2ⁿ – 1. 


moves = 0

def tower_of_hanoi(n, source, auxiliary, destination):

    global moves

    # Base Case
    if n == 1:
        moves += 1
        print(f"Move disk 1 from {source} to {destination}")
        return

    # Move n-1 disks from Source to Auxiliary
    tower_of_hanoi(n - 1, source, destination, auxiliary)

    # Move largest disk to Destination
    moves += 1
    print(f"Move disk {n} from {source} to {destination}")

    # Move n-1 disks from Auxiliary to Destination
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# Main Program
n = 3

print(f"Tower of Hanoi with {n} disks:")

tower_of_hanoi(n, 'A', 'B', 'C')

print(f"Total number of moves = {moves} (2^{n} - 1 = {2**n - 1})")