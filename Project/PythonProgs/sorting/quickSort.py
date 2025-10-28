"""
QuickSort Algorithm

This program allows the user to enter a list of numbers and sorts them
using the QuickSort algorithm — a divide and conquer sorting technique.

Steps:
1. Select a pivot element.
2. Partition the list so that elements smaller than pivot go to the left,
   and larger ones go to the right.
3. Recursively sort both partitions.
"""

# Function to perform partition
def partition(arr, low, high):
    pivot = arr[high]  # last element is taken as pivot
    i = low - 1        # smaller element pointer
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # Swap if element smaller than pivot
    arr[i + 1], arr[high] = arr[high], arr[i + 1]  # Placing pivot at correct position
    return i + 1

# Function to implement quicksort recursively
def quicksort(arr, low, high):
    if low < high:
        # Find pivot index
        pi = partition(arr, low, high)
        # Sort left and right partitions
        quicksort(arr, low, pi - 1)
        quicksort(arr, pi + 1, high)

#Main: Input and printing output
user_input = input("Enter numbers: ")
arr = [int(x) for x in user_input.split()]

print(f"\nOriginal List: {arr}")

quicksort(arr, 0, len(arr) - 1)

print(f"Sorted List: {arr}")
print("\n✅ Sorting completed successfully!")