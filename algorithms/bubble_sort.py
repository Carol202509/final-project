"""
Bubble Sort Algorithm with Step-by-Step Tracking
Time Complexity: O(n²)
Space Complexity: O(1)
"""

def bubble_sort(arr):
    """
    Generator function that yields each step of the bubble sort algorithm.
    
    Args:
        arr: List of numbers to sort
        
    Yields:
        tuple: (array_state, comparing_indices, swapped_indices, sorted_indices, comparisons, swaps)
    """
    
    # Step 1: Make a copy of the input array so we don't modify the original
    array = arr.copy()
    
    # Step 2: Get the length of the array (how many elements to sort)
    arr_length = len(array)
    
    # Step 3: Initialize counters to track comparisons and swaps
    comparisons = 0  # Counts how many times we compare two elements
    swaps = 0        # Counts how many times we swap two elements


    # Step 5: Outer loop - controls how many passes through the array
    # Each pass moves one more element to its final sorted position
    for i in range(arr_length):
        
        # Step 6: Inner loop - compares adjacent pairs in this pass
        # We use (arr_length - 1 - i) because:
        #   - arr_length - 1: we compare pairs, so stop before last element
        #   - minus i: skip the last i elements (already sorted from previous passes)
        for j in range(arr_length - 1 - i):
            
            # Step 7: Increment comparison counter (we're comparing array[j] and array[j+1])
            comparisons += 1
            
            # Step 8: Determine which indices are already in their final sorted position
            # After i passes, the last i elements are sorted
            if i > 0:
                sorted_indices = tuple(range(arr_length - i, arr_length))
            else:
                sorted_indices = ()  # On first pass, nothing is sorted yet
            
            # Step 9: Compare adjacent elements and swap if out of order
                # Always yield the comparison step first (no swap yet)
                yield (array.copy(), (j, j + 1), (), sorted_indices, comparisons, swaps)
                if array[j] > array[j + 1]:
                    # Elements are out of order - SWAP them
                    array[j], array[j + 1] = array[j + 1], array[j]
                    swaps += 1
                    # Yield this step: we swapped after comparison
                    yield (array.copy(), (j, j + 1), (j, j + 1), sorted_indices, comparisons, swaps)

    # Step 10: Yield final state - all elements are now sorted
    # No comparing or swapping happening, all indices are in sorted position
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)

