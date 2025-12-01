"""
Insertion Sort Algorithm with Step-by-Step Tracking
Time Complexity: O(n²)
Space Complexity: O(1)
"""

def insertion_sort(arr):
    """
    Generator function that yields each step of the insertion sort algorithm.
    
    Args:
        arr: List of numbers to sort
        
    Yields:
        tuple: (array_state, comparing_indices, swapped_indices, sorted_indices, comparisons, swaps)
    """
    # Step 1: Make a copy of the input array so we don't modify the original
    array = arr.copy()
    
    # Step 2: Get the length of the array
    arr_length = len(array)
    
    # Step 3: Initialize counters to track comparisons and shifts/swaps
    comparisons = 0  # Counts how many times we compare two elements
    swaps = 0        # Counts how many times we shift/move elements


    # Step 5: Outer loop - pick each element starting from index 1
    # We start at 1 because a single element (index 0) is already "sorted"
    for i in range(1, arr_length):

        # Step 6: Save the current element we want to insert into the sorted portion
        # This is called the "key" - it's like picking up a card to insert
        key = array[i]

        # Step 7: Start comparing backwards from position i-1
        # j will move backwards through the sorted portion (indices 0 to i-1)
        j = i - 1
        
        # Step 8: While loop to find the correct position for the key
        # Two conditions (BOTH must be true to continue):
        #   1. j >= 0: Haven't gone past the beginning of the array
        #   2. array[j] > key: Current element is larger than key (need to shift it)
        while j >= 0 and array[j] > key:
            # Step 9: Increment comparison counter and show comparison
            comparisons += 1
            
            # Calculate sorted indices
            sorted_indices = tuple(range(i + 1))
            
            # Yield comparison step BEFORE swapping
            yield (array.copy(), (j, i), (), sorted_indices, comparisons, swaps)
            
            # Step 10: Shift the element at position j one position to the right
            # This makes space for the key to be inserted
            array[j + 1] = array[j]
            
            # Step 11: Increment swap counter
            swaps += 1

            # Step 12: Yield this step showing the shift operation
            # Show both the destination (j+1) and the key position (i) to track movement
            yield (array.copy(), (i,), (j, j + 1), sorted_indices, comparisons, swaps)
            
            # Step 13: Move backwards to check the next element
            j -= 1
        
        # Step 14: One final comparison if we stopped because array[j] <= key
        # (not because we reached the beginning)
        if j >= 0:
            comparisons += 1

        # Step 15: Insert the key in the correct position
        # After the while loop, j+1 is the right position for key
        array[j + 1] = key

        # Step 16: Calculate sorted indices after insertion
        sorted_indices = tuple(range(i + 1))

        # Step 17: Yield after the key is inserted in its correct position
        # No comparing or swapping happening at this moment
        yield (array.copy(), (), (), sorted_indices, comparisons, swaps)

    # Step 18: Yield final state - all elements are now sorted
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)

