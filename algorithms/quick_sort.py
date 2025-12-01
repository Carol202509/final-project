"""
Quick Sort Algorithm with Step-by-Step Tracking
Time Complexity: O(n log n) average, O(n²) worst
Space Complexity: O(log n)
"""

def quick_sort(arr):
    """
    Generator function that yields each step of the quick sort algorithm.
    
    Args:
        arr: List of numbers to sort
        
    Yields:
        tuple: (array_state, comparing_indices, swapped_indices, sorted_indices, comparisons, swaps)
    """
    # Step 1: Make a copy of the input array so we don't modify the original
    array = arr.copy()
    
    # Step 2: Get the length of the array
    arr_length = len(array)
    
    # Step 3: Initialize counters to track comparisons and swaps
    comparisons = 0  # Counts how many times we compare two elements
    swaps = 0        # Counts how many times we swap elements
    
    # Step 4: Track which indices are in their final sorted position
    sorted_indices = set()  # Use a set for efficient lookups
    
    
    # Step 6: Define the partition function (not a generator)
    # This rearranges array[low:high+1] around a pivot
    def partition(low, high):
        """
        Partition array segment [low, high] around pivot (last element).
        Returns the final index of the pivot.
        
        After partitioning:
        - Elements < pivot are on the left
        - Pivot is in its sorted position
        - Elements > pivot are on the right
        """
        nonlocal comparisons, swaps  # Access outer function's counters
        
        # Step 6a: Choose pivot as the last element
        pivot = array[high]
        
        # Step 6b: i is the boundary between smaller and larger elements
        # Start at low-1 (before the segment)
        i = low - 1
        
        # Step 6c: Scan through elements from low to high-1
        for j in range(low, high):
            comparisons += 1
            # Yield comparison step
            yield (array.copy(), (j, high), (), tuple(sorted_indices), comparisons, swaps)
            # Step 6d: Compare current element with pivot
            if array[j] <= pivot:
                # Element is small enough, move it to the left side
                i += 1
                # Swap if needed
                if i != j:
                    array[i], array[j] = array[j], array[i]
                    swaps += 1
                    # Yield swap step
                    yield (array.copy(), (i, j), (i, j), tuple(sorted_indices), comparisons, swaps)
        
        # Step 6e: Place pivot in its final sorted position
        # Swap pivot with element at i+1
        if i + 1 != high:
            array[i + 1], array[high] = array[high], array[i + 1]
            swaps += 1
            # Yield swap step for pivot
            yield (array.copy(), (i + 1, high), (i + 1, high), tuple(sorted_indices), comparisons, swaps)
        
        # Step 6f: Mark pivot position as sorted
        pivot_index = i + 1
        sorted_indices.add(pivot_index)
        
        # Return the pivot's final position using generator return
        return pivot_index
    
    # Step 7: Define the recursive quick_sort_helper generator
    def quick_sort_helper(low, high):
        """
        Recursively sort array segment [low, high].
        This is a generator that yields steps.
        """
        nonlocal comparisons, swaps
        
        # Step 7a: Base case - if segment has 0 or 1 elements, it's sorted
        if low < high:
            # Step 7b: Partition and get pivot position
            partition_gen = partition(low, high)
            try:
                while True:
                    step = next(partition_gen)
                    yield step
            except StopIteration as e:
                pivot_index = e.value
            # Step 7c: Yield state after partition (pivot in sorted position)
            yield (array.copy(), (), (), tuple(sorted_indices), comparisons, swaps)
            # Step 7d: Recursively sort left sub-array (before pivot)
            yield from quick_sort_helper(low, pivot_index - 1)
            # Step 7e: Recursively sort right sub-array (after pivot)
            yield from quick_sort_helper(pivot_index + 1, high)
        elif low == high:
            # Single element is automatically sorted
            sorted_indices.add(low)
            yield (array.copy(), (), (), tuple(sorted_indices), comparisons, swaps)
        # else: low > high, do nothing
    
    # Step 8: Start recursive sorting on the entire array
    if arr_length > 0:
        yield from quick_sort_helper(0, arr_length - 1)
    
    # Step 9: Yield final state - all elements sorted
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)
