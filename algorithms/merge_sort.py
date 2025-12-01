"""
Merge Sort Algorithm with Step-by-Step Tracking
Time Complexity: O(n log n)
Space Complexity: O(n)
"""

def merge_sort(arr):
    """
    Generator function that yields each step of the merge sort algorithm.
    
    Args:
        arr: List of numbers to sort
        
    Yields:
        tuple: (array_state, comparing_indices, swapped_indices, sorted_indices, comparisons, swaps)
    """
    # Step 1: Make a copy of the input array so we don't modify the original
    array = arr.copy()
    
    # Step 2: Get the length of the array
    arr_length = len(array)
    
    # Step 3: Initialize counters to track comparisons and operations
    comparisons = 0  # Counts how many times we compare two elements
    swaps = 0        # Counts merge operations (copying elements)
    
    # Step 4: Track which indices are in their final sorted position
    sorted_indices = set()  # Use a set for efficient lookups
    
    
    # Step 6: Define the merge function
    # This merges two sorted sub-arrays into one sorted array
    def merge(left_start, mid, right_end):
        """
        Merge two sorted sub-arrays: [left_start...mid] and [mid+1...right_end]
        
        Concept: Like merging two sorted decks of cards
        - Compare top cards from each deck
        - Take the smaller one
        - Repeat until one deck is empty
        - Copy remaining cards from other deck
        """
        nonlocal comparisons, swaps
        
        # Step 6a: Create temporary arrays for left and right sub-arrays
        left = array[left_start:mid + 1].copy()
        right = array[mid + 1:right_end + 1].copy()
        
        # Step 6b: Initialize pointers for left, right, and merged array
        i = 0  # Pointer for left sub-array
        j = 0  # Pointer for right sub-array
        k = left_start  # Pointer for merged array (starts at left_start)
        
        # Step 6c: Merge elements from left and right sub-arrays
        # Continue while both sub-arrays have elements
        while i < len(left) and j < len(right):
            comparisons += 1
            # Yield comparison step (indices being compared)
            yield (array.copy(), (left_start + i, mid + 1 + j), (), tuple(sorted_indices), comparisons, swaps)
            # Step 6d: Compare elements and take the smaller one
            if left[i] <= right[j]:
                # Take from left sub-array
                array[k] = left[i]
                # Yield swap/merge step
                swaps += 1
                yield (array.copy(), (), (k,), tuple(sorted_indices), comparisons, swaps)
                i += 1
            else:
                # Take from right sub-array
                array[k] = right[j]
                # Yield swap/merge step
                swaps += 1
                yield (array.copy(), (), (k,), tuple(sorted_indices), comparisons, swaps)
                j += 1
            k += 1
        
        # Step 6f: Copy remaining elements from left sub-array (if any)
        while i < len(left):
            array[k] = left[i]
            swaps += 1
            yield (array.copy(), (), (k,), tuple(sorted_indices), comparisons, swaps)
            i += 1
            k += 1
        
        # Step 6g: Copy remaining elements from right sub-array (if any)
        while j < len(right):
            array[k] = right[j]
            swaps += 1
            yield (array.copy(), (), (k,), tuple(sorted_indices), comparisons, swaps)
            j += 1
            k += 1
        
        # Step 6h: After merge, this range is sorted
        # Mark indices in [left_start, right_end] as sorted if this is a complete segment
        if right_end - left_start + 1 == arr_length:
            # This was the final merge - everything is sorted
            for idx in range(left_start, right_end + 1):
                sorted_indices.add(idx)
    
    # Step 7: Define the recursive merge_sort_helper function
    def merge_sort_helper(left, right):
        """
        Recursively sort array segment [left, right] using merge sort.
        
        Divide: Split array in half
        Conquer: Recursively sort each half
        Combine: Merge the two sorted halves
        """
        nonlocal comparisons, swaps
        
        # Step 7a: Base case - segment has 0 or 1 elements (already sorted)
        if left >= right:
            if left == right:
                # Single element is automatically sorted
                sorted_indices.add(left)
                yield (array.copy(), (), (), tuple(sorted_indices), comparisons, swaps)
            return
        
        # Step 7b: Find the middle point to divide array into two halves
        mid = (left + right) // 2
        
        # Step 7c: Recursively sort the left half [left...mid]
        yield from merge_sort_helper(left, mid)
        
        # Step 7d: Recursively sort the right half [mid+1...right]
        yield from merge_sort_helper(mid + 1, right)
        
        # Step 7e: Merge the two sorted halves
        yield from merge(left, mid, right)
        
        # Step 7f: After merging, this segment is sorted
        # Yield state showing the merged segment
        yield (array.copy(), (), (), tuple(sorted_indices), comparisons, swaps)
    
    # Step 8: Start recursive sorting on the entire array
    if arr_length > 0:
        yield from merge_sort_helper(0, arr_length - 1)
    
    # Step 9: Yield final state - all elements sorted
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)
