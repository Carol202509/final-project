"""
Quick Sort Algorithm with Step-by-Step Tracking
Time Complexity: O(n log n) average, O(n²) worst case
Space Complexity: O(log n) for recursion stack
"""

def quick_sort(arr):
    """
    Generator function that yields each step of the quick sort algorithm.
    
    Quick Sort works by:
    1. Choosing a pivot element
    2. Partitioning array so smaller elements are left, larger are right
    3. Recursively sorting the left and right partitions
    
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
    sorted_indices = set()  # Track elements in final position
    
    def partition(low, high):
        """
        Partition array segment [low, high] around pivot (last element).
        
        Rearranges elements so:
        - All elements < pivot move to the left
        - Pivot moves to its final sorted position
        - All elements > pivot move to the right
        
        Args:
            low: Start index of segment to partition
            high: End index of segment (pivot location)
            
        Returns:
            int: Final index of the pivot element
        """
        nonlocal comparisons, swaps
        
        # Choose the last element as pivot
        pivot = array[high]
        
        # i marks the boundary between smaller and larger elements
        i = low - 1
        
        # Compare each element with pivot
        for j in range(low, high):
            comparisons += 1
                                                                        
            # Show comparison
            yield (array.copy(), (j, high), (), tuple(sorted_indices), 
                   comparisons, swaps)
            
            # If element is smaller than or equal to pivot, move it left
            if array[j] <= pivot:
                i += 1
                
                # Swap elements if positions are different
                if i != j:
                    array[i], array[j] = array[j], array[i]
                    swaps += 1
                    
                    # Show swap
                    yield (array.copy(), (i, j), (i, j), tuple(sorted_indices), 
                           comparisons, swaps)
        
        # Place pivot in its final sorted position
        pivot_index = i + 1
        if pivot_index != high:
            array[pivot_index], array[high] = array[high], array[pivot_index]
            swaps += 1
            
            # Show pivot placement
            yield (array.copy(), (pivot_index, high), (pivot_index, high), 
                   tuple(sorted_indices), comparisons, swaps)
        
        # Mark pivot as sorted
        sorted_indices.add(pivot_index)
        
        return pivot_index
    
    def quick_sort_recursive(low, high):
        """
        Recursively sort array segment [low, high].
        
        Args:
            low: Start index of segment to sort
            high: End index of segment to sort
        """
        nonlocal comparisons, swaps
        
        # Base case: segment is empty or has one element
        if low >= high:
            if low == high:
                # Single element is already sorted
                sorted_indices.add(low)
                yield (array.copy(), (), (), tuple(sorted_indices), 
                       comparisons, swaps)
            return
        
        # Partition the segment and get pivot position
        partition_gen = partition(low, high)
        pivot_index = None
        
        try:
            while True:
                step = next(partition_gen)
                yield step
        except StopIteration as e:
            pivot_index = e.value
        
        # Show state after partitioning
        yield (array.copy(), (), (), tuple(sorted_indices), comparisons, swaps)
        
        # Recursively sort left partition (elements before pivot)
        yield from quick_sort_recursive(low, pivot_index - 1)
        
        # Recursively sort right partition (elements after pivot)
        yield from quick_sort_recursive(pivot_index + 1, high)
    
    # Start recursive sorting on entire array
    if arr_length > 0:
        yield from quick_sort_recursive(0, arr_length - 1)
    
    # Yield final state with all elements marked as sorted
    yield (array.copy(), (), (), tuple(range(arr_length)), comparisons, swaps)

