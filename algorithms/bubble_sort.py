"""
Bubble Sort Algorithm with Step-by-Step Tracking

Bubble sort repeatedly compares adjacent elements and swaps them if they're
in the wrong order. After each pass, the largest unsorted element "bubbles up"
to its final position.

Time Complexity: O(n²)
Space Complexity: O(1)
"""

def bubble_sort(arr):
    """
    Generator function that yields each step of the bubble sort algorithm.
    
    Algorithm:
    1. Compare each pair of adjacent elements
    2. Swap them if they're in the wrong order
    3. Repeat until no more swaps are needed
    4. After each pass, one more element is in its final position
    
    Args:
        arr: List of numbers to sort
        
    Yields:
        tuple: (array_state, comparing_indices, swapped_indices, 
                sorted_indices, comparisons, swaps)
    """
    # Create a copy to avoid modifying the original array
    array = arr.copy()
    arr_length = len(array)
    
    # Initialize performance counters
    comparisons = 0
    swaps = 0

    # Outer loop: Each pass bubbles one element to its final position
    for i in range(arr_length):
        # Inner loop: Compare adjacent pairs in the unsorted portion
        # Stop at (arr_length - 1 - i) because last i elements are already sorted
        for j in range(arr_length - 1 - i):
            comparisons += 1
            
            # Calculate which elements are in their final sorted positions
            # After i passes, the last i elements are sorted
            sorted_indices = tuple(range(arr_length - i, arr_length)) if i > 0 else ()
            
            # Yield comparison step before potential swap
            yield (array.copy(), (j, j + 1), (), sorted_indices, comparisons, swaps)
            
            # Check if elements need to be swapped
            if array[j] > array[j + 1]:
                # Elements are out of order - swap them
                array[j], array[j + 1] = array[j + 1], array[j]
                swaps += 1
                
                # Yield swap step
                yield (array.copy(), (j, j + 1), (j, j + 1), sorted_indices, 
                       comparisons, swaps)

    # Yield final state with all elements sorted
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)
