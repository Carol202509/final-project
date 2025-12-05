"""
Insertion Sort Algorithm with Step-by-Step Tracking

Insertion sort builds a sorted array one element at a time by repeatedly
taking the next unsorted element and inserting it into its correct position
in the sorted portion.

Time Complexity: O(n²)
Space Complexity: O(1)
"""

def insertion_sort(arr):
    """
    Generator function that yields each step of the insertion sort algorithm.
    
    Algorithm:
    1. Start with the second element (first element is already "sorted")
    2. Compare it with elements in the sorted portion (moving backward)
    3. Shift larger elements to the right to make space
    4. Insert the current element in its correct position
    5. Repeat for all elements
    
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

    # Outer loop: Pick each element starting from index 1
    # (single element at index 0 is already considered sorted)
    for i in range(1, arr_length):
        # Save the current element to insert into the sorted portion
        key = array[i]
        
        # Start comparing backward from position i-1
        j = i - 1
        
        # Shift elements to the right until we find the correct position for key
        while j >= 0 and array[j] > key:
            comparisons += 1
            
            # Calculate sorted indices (elements from 0 to i)
            sorted_indices = tuple(range(i + 1))
            
            # Yield comparison step before shifting
            yield (array.copy(), (j, i), (), sorted_indices, comparisons, swaps)
            
            # Shift element to the right to make space for key
            array[j + 1] = array[j]
            swaps += 1

            # Yield shift operation
            yield (array.copy(), (i,), (j, j + 1), sorted_indices, comparisons, swaps)
            
            # Move backward to check next element
            j -= 1
        
        # One final comparison if we stopped because array[j] <= key
        if j >= 0:
            comparisons += 1

        # Insert the key in its correct position
        array[j + 1] = key

        # Update sorted indices after insertion
        sorted_indices = tuple(range(i + 1))

        # Yield state after key is inserted
        yield (array.copy(), (), (), sorted_indices, comparisons, swaps)

    # Yield final state with all elements sorted
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)
