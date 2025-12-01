"""
Selection Sort Algorithm with Step-by-Step Tracking
Time Complexity: O(n²)
Space Complexity: O(1)
"""

def selection_sort(arr):
    """
    Generator function that yields each step of the selection sort algorithm.
    
    Args:
        arr: List of numbers to sort
        
    Yields:
        tuple: (array_state, comparing_indices, swapped_indices, sorted_indices, comparisons, swaps)
    """
    # Step 1: Make a copy of the input array so we don't modify the original
    new_arr = arr.copy()
    
    # Step 2: Get the length of the array
    arr_length = len(new_arr)
    
    # Step 3: Initialize counters to track comparisons and swaps
    comparisons = 0  # Counts how many times we compare two elements
    swaps = 0        # Counts how many times we swap elements


    # Step 5: Outer loop - for each position from 0 to n-2
    # We go to n-2 because after n-1 passes, the last element is automatically sorted
    for i in range(arr_length - 1):
        
        # Step 6: Assume the element at position i is the minimum
        # This is the starting point for our search
        min_index = i
        
        # Step 7: Inner loop - search for the actual minimum in the unsorted portion
        # We search from i+1 to the end of the array
        for j in range(i + 1, arr_length):
            
            # Step 8: Increment comparison counter (we're comparing array[j] with array[min_index])
            comparisons += 1
            
            # Step 9: Calculate which indices are already sorted
            # After i passes, the first i elements are in their final sorted positions
            sorted_indices = tuple(range(i)) if i > 0 else ()
            
            # Step 10: Check if we found a smaller element
            if new_arr[j] < new_arr[min_index]:
                # Step 11: Update min_index to the new smaller element
                min_index = j
            
            # Step 12: Yield this comparison step
            # comparing_indices: (min_index, j) - we're comparing current min with j
            # swapped_indices: () - no swap during search, only comparison
            yield (new_arr.copy(), (min_index, j), (), sorted_indices, comparisons, swaps)
        
        # Step 13: After finding the minimum, swap it with position i (if needed)
        if min_index != i:  # Only swap if minimum is not already at position i
            # Perform the swap
            new_arr[i], new_arr[min_index] = new_arr[min_index], new_arr[i]
            swaps += 1
            
            # Step 14: Calculate sorted indices after this pass
            # After swapping, positions 0 to i are now sorted
            sorted_indices = tuple(range(i + 1))
            
            # Step 15: Yield the swap step
            # comparing_indices: () - not comparing anymore
            # swapped_indices: (i, min_index) - we swapped these two positions
            yield (new_arr.copy(), (), (i, min_index), sorted_indices, comparisons, swaps)
        else:
            # Step 16: Element is already in correct position, just update sorted boundary
            sorted_indices = tuple(range(i + 1))
            
            # Yield to show position i is now sorted (no swap needed)
            yield (new_arr.copy(), (), (), sorted_indices, comparisons, swaps)

    # Step 17: Yield final state - all elements are now sorted
    yield (new_arr.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)

