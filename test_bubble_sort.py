"""
Test file for Bubble Sort Algorithm
Tests various scenarios to ensure the bubble_sort function works correctly
"""

from algorithms.bubble_sort import bubble_sort


def test_basic_sorting():
    """Test that the function sorts a simple unsorted array"""
    steps = list(bubble_sort([3, 1, 2]))
    final_array = steps[-1][0]
    assert final_array == [1, 2, 3], f"Expected [1, 2, 3], got {final_array}"
    print("✅ test_basic_sorting passed")


def test_empty_array():
    """Test with empty array"""
    steps = list(bubble_sort([]))
    final_array = steps[-1][0]
    assert final_array == [], f"Expected [], got {final_array}"
    print("✅ test_empty_array passed")


def test_single_element():
    """Test with single element"""
    steps = list(bubble_sort([5]))
    final_array = steps[-1][0]
    assert final_array == [5], f"Expected [5], got {final_array}"
    print("✅ test_single_element passed")


def test_already_sorted():
    """Test with already sorted array"""
    steps = list(bubble_sort([1, 2, 3, 4, 5]))
    final_array = steps[-1][0]
    assert final_array == [1, 2, 3, 4, 5], f"Expected [1, 2, 3, 4, 5], got {final_array}"
    print("✅ test_already_sorted passed")


def test_reverse_sorted():
    """Test with reverse sorted array (worst case)"""
    steps = list(bubble_sort([5, 4, 3, 2, 1]))
    final_array = steps[-1][0]
    assert final_array == [1, 2, 3, 4, 5], f"Expected [1, 2, 3, 4, 5], got {final_array}"
    print("✅ test_reverse_sorted passed")


def test_duplicates():
    """Test with duplicate values"""
    steps = list(bubble_sort([3, 1, 2, 1, 3]))
    final_array = steps[-1][0]
    assert final_array == [1, 1, 2, 3, 3], f"Expected [1, 1, 2, 3, 3], got {final_array}"
    print("✅ test_duplicates passed")


def test_all_same():
    """Test when all elements are the same"""
    steps = list(bubble_sort([5, 5, 5, 5]))
    final_array = steps[-1][0]
    assert final_array == [5, 5, 5, 5], f"Expected [5, 5, 5, 5], got {final_array}"
    print("✅ test_all_same passed")


def test_initial_state():
    """Test the first yield is the initial state"""
    steps = list(bubble_sort([3, 2, 1]))
    first_step = steps[0]
    
    # First step should be: (original_array, no_compare, no_swap, no_sorted, 0, 0)
    expected = ([3, 2, 1], (), (), (), 0, 0)
    assert first_step == expected, f"Expected {expected}, got {first_step}"
    print("✅ test_initial_state passed")


def test_tuple_format():
    """Test each step yields a 6-element tuple with correct types"""
    steps = list(bubble_sort([3, 2, 1]))
    
    for i, step in enumerate(steps):
        assert len(step) == 6, f"Step {i} has {len(step)} elements, expected 6"
        
        array, comparing, swapped, sorted_idx, comparisons, swaps = step
        assert isinstance(array, list), f"Step {i}: array should be list"
        assert isinstance(comparing, tuple), f"Step {i}: comparing should be tuple"
        assert isinstance(swapped, tuple), f"Step {i}: swapped should be tuple"
        assert isinstance(sorted_idx, tuple), f"Step {i}: sorted_idx should be tuple"
        assert isinstance(comparisons, int), f"Step {i}: comparisons should be int"
        assert isinstance(swaps, int), f"Step {i}: swaps should be int"
    
    print("✅ test_tuple_format passed")


def test_comparison_count():
    """Test that comparisons are counted correctly"""
    # For [3, 2, 1], we need at least 3 comparisons
    steps = list(bubble_sort([3, 2, 1]))
    final_step = steps[-1]
    comparisons = final_step[4]
    
    assert comparisons >= 3, f"Expected at least 3 comparisons, got {comparisons}"
    print(f"✅ test_comparison_count passed (comparisons: {comparisons})")


def test_swap_count():
    """Test that swaps are counted for unsorted array"""
    steps = list(bubble_sort([3, 2, 1]))
    final_step = steps[-1]
    swaps = final_step[5]
    
    # [3,2,1] requires at least 3 swaps to sort
    assert swaps >= 3, f"Expected at least 3 swaps, got {swaps}"
    print(f"✅ test_swap_count passed (swaps: {swaps})")


def test_no_swaps_when_sorted():
    """Test that already sorted array has no swaps"""
    steps = list(bubble_sort([1, 2, 3]))
    final_step = steps[-1]
    swaps = final_step[5]
    
    assert swaps == 0, f"Expected 0 swaps for sorted array, got {swaps}"
    print("✅ test_no_swaps_when_sorted passed")


def test_original_unchanged():
    """Test that original array is not modified"""
    original = [3, 2, 1]
    original_copy = original.copy()
    
    # Run bubble sort
    list(bubble_sort(original))
    
    # Original should be unchanged
    assert original == original_copy, f"Original array was modified! {original}"
    print("✅ test_original_unchanged passed")


def test_yields_multiple_steps():
    """Test that it yields multiple steps"""
    steps = list(bubble_sort([3, 2, 1]))
    
    # Should yield initial state + comparison steps + final state
    assert len(steps) > 2, f"Expected more than 2 steps, got {len(steps)}"
    print(f"✅ test_yields_multiple_steps passed (total steps: {len(steps)})")


def test_comparing_indices():
    """Test that comparing_indices are set during comparisons"""
    steps = list(bubble_sort([3, 2, 1]))
    
    # Check some middle steps have comparing indices
    middle_steps = steps[1:-1]  # Skip first and last
    has_comparing = any(step[1] != () for step in middle_steps)
    assert has_comparing, "No comparing indices found in middle steps"
    print("✅ test_comparing_indices passed")


def test_swapped_indices():
    """Test that swapped_indices are set when swaps occur"""
    steps = list(bubble_sort([3, 2, 1]))
    
    # Should have at least one step with a swap
    has_swap = any(step[2] != () for step in steps)
    assert has_swap, "No swapped indices found"
    print("✅ test_swapped_indices passed")


def test_sorted_indices_final():
    """Test that all indices are marked sorted at the end"""
    steps = list(bubble_sort([3, 2, 1]))
    final_step = steps[-1]
    sorted_indices = final_step[3]
    
    # At the end, all indices should be marked as sorted
    expected = (0, 1, 2)
    assert sorted_indices == expected, f"Expected {expected}, got {sorted_indices}"
    print("✅ test_sorted_indices_final passed")


def test_large_array():
    """Test with a larger array"""
    large_array = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    steps = list(bubble_sort(large_array))
    final_array = steps[-1][0]
    
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert final_array == expected, f"Expected {expected}, got {final_array}"
    print("✅ test_large_array passed")


def test_negative_numbers():
    """Test with negative numbers"""
    steps = list(bubble_sort([3, -1, 2, -5, 0]))
    final_array = steps[-1][0]
    
    expected = [-5, -1, 0, 2, 3]
    assert final_array == expected, f"Expected {expected}, got {final_array}"
    print("✅ test_negative_numbers passed")


def run_all_tests():
    """Run all tests and print summary"""
    print("=" * 60)
    print("Running Bubble Sort Tests")
    print("=" * 60)
    
    tests = [
        test_basic_sorting,
        test_empty_array,
        test_single_element,
        test_already_sorted,
        test_reverse_sorted,
        test_duplicates,
        test_all_same,
        test_initial_state,
        test_tuple_format,
        test_comparison_count,
        test_swap_count,
        test_no_swaps_when_sorted,
        test_original_unchanged,
        test_yields_multiple_steps,
        test_comparing_indices,
        test_swapped_indices,
        test_sorted_indices_final,
        test_large_array,
        test_negative_numbers,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"❌ {test.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"❌ {test.__name__} ERROR: {e}")
            failed += 1
    
    print("\n" + "=" * 60)
    print(f"Test Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    if failed == 0:
        print("\n🎉 All tests passed! Your bubble sort is working correctly!")
    else:
        print(f"\n⚠️  {failed} test(s) failed. Please review the errors above.")


if __name__ == "__main__":
    run_all_tests()
