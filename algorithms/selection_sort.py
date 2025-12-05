"""
Selection Sort Algorithm with Step-by-Step Tracking

Selection sort divides the array into sorted and unsorted portions. It repeatedly
finds the minimum element from the unsorted portion and places it at the beginning
of the unsorted portion.

Time Complexity: O(n²)
Space Complexity: O(1)
"""

def selection_sort(arr):
    """
    Generator function that yields each step of the selection sort algorithm.
    
    Algorithm:
    1. Find the minimum element in the unsorted portion
    2. Swap it with the first element of the unsorted portion
    3. Move the boundary between sorted and unsorted portions one position right
    4. Repeat until the entire array is sorted
    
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

    # Outer loop: For each position from 0 to n-2
    # (after n-1 passes, the last element is automatically sorted)
    for i in range(arr_length - 1):
        # Assume the first element in unsorted portion is the minimum
        min_index = i
        
        # Inner loop: Search for the actual minimum in unsorted portion
        for j in range(i + 1, arr_length):
            comparisons += 1
            
            # Calculate which elements are already in their final positions
            sorted_indices = tuple(range(i)) if i > 0 else ()
            
            # Check if we found a smaller element
            if array[j] < array[min_index]:
                # Update min_index to the new minimum
                min_index = j
            
            # Yield comparison step
            yield (array.copy(), (min_index, j), (), sorted_indices, comparisons, swaps)
        
        # After finding the minimum, swap it with position i (if needed)
        if min_index != i:
            # Perform the swap
            array[i], array[min_index] = array[min_index], array[i]
            swaps += 1
            
            # Update sorted indices after swap
            sorted_indices = tuple(range(i + 1))
            
            # Yield swap step
            yield (array.copy(), (), (i, min_index), sorted_indices, comparisons, swaps)
        else:
            # Element is already in correct position
            sorted_indices = tuple(range(i + 1))
            
            # Yield to show this position is now sorted
            yield (array.copy(), (), (), sorted_indices, comparisons, swaps)

    # Yield final state with all elements sorted
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)
