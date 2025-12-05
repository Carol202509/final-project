"""
Merge Sort Algorithm with Step-by-Step Tracking

Merge sort is a divide-and-conquer algorithm that divides the array into halves,
recursively sorts them, and then merges the sorted halves together.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

def merge_sort(arr):
    """
    Generator function that yields each step of the merge sort algorithm.
    
    Algorithm:
    1. Divide: Split the array into two halves
    2. Conquer: Recursively sort each half
    3. Combine: Merge the two sorted halves together
    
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
    swaps = 0  # Counts merge operations (element copies)
    
    # Track which elements are in their final sorted positions
    sorted_indices = set()
    
    def merge(left_start, mid, right_end):
        """
        Merge two sorted sub-arrays into one sorted array.
        
        Merges [left_start...mid] and [mid+1...right_end] into a single
        sorted sub-array, similar to merging two sorted decks of cards.
        
        Args:
            left_start: Start index of left sub-array
            mid: End index of left sub-array
            right_end: End index of right sub-array
        """
        nonlocal comparisons, swaps
        
        # Create temporary arrays for left and right sub-arrays
        left = array[left_start:mid + 1].copy()
        right = array[mid + 1:right_end + 1].copy()
        
        # Initialize pointers for left, right, and merged arrays
        i = 0  # Pointer for left sub-array
        j = 0  # Pointer for right sub-array
        k = left_start  # Pointer for merged array
        
        # Merge elements from both sub-arrays
        while i < len(left) and j < len(right):
            comparisons += 1
            
            # Yield comparison step
            yield (array.copy(), (left_start + i, mid + 1 + j), (), 
                   tuple(sorted_indices), comparisons, swaps)
            
            # Take the smaller element
            if left[i] <= right[j]:
                array[k] = left[i]
                swaps += 1
                
                # Yield merge step
                yield (array.copy(), (), (k,), tuple(sorted_indices), comparisons, swaps)
                i += 1
            else:
                array[k] = right[j]
                swaps += 1
                
                # Yield merge step
                yield (array.copy(), (), (k,), tuple(sorted_indices), comparisons, swaps)
                j += 1
            k += 1
        
        # Copy remaining elements from left sub-array (if any)
        while i < len(left):
            array[k] = left[i]
            swaps += 1
            yield (array.copy(), (), (k,), tuple(sorted_indices), comparisons, swaps)
            i += 1
            k += 1
        
        # Copy remaining elements from right sub-array (if any)
        while j < len(right):
            array[k] = right[j]
            swaps += 1
            yield (array.copy(), (), (k,), tuple(sorted_indices), comparisons, swaps)
            j += 1
            k += 1
        
        # After merge, mark this range as sorted if it's the complete array
        if right_end - left_start + 1 == arr_length:
            for idx in range(left_start, right_end + 1):
                sorted_indices.add(idx)
    
    def merge_sort_helper(left, right):
        """
        Recursively sort array segment [left, right] using merge sort.
        
        Args:
            left: Start index of segment to sort
            right: End index of segment to sort
        """
        nonlocal comparisons, swaps
        
        # Base case: segment has 0 or 1 elements (already sorted)
        if left >= right:
            if left == right:
                # Single element is automatically sorted
                sorted_indices.add(left)
                yield (array.copy(), (), (), tuple(sorted_indices), comparisons, swaps)
            return
        
        # Find the middle point to divide array into two halves
        mid = (left + right) // 2
        
        # Recursively sort the left half
        yield from merge_sort_helper(left, mid)
        
        # Recursively sort the right half
        yield from merge_sort_helper(mid + 1, right)
        
        # Merge the two sorted halves
        yield from merge(left, mid, right)
        
        # Yield state after merging
        yield (array.copy(), (), (), tuple(sorted_indices), comparisons, swaps)
    
    # Start recursive sorting on the entire array
    if arr_length > 0:
        yield from merge_sort_helper(0, arr_length - 1)
    
    # Yield final state with all elements sorted
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)
