"""
Test suite for the quick_sort generator.
Covers common scenarios and metadata validation.
"""

from algorithms.quick_sort import quick_sort


def _collect_steps(values):
    steps = list(quick_sort(values))
    assert steps, "quick_sort yielded no steps"
    return steps


def _final_array(values):
    steps = _collect_steps(values)
    return steps[-1][0]


def test_basic_sorting():
    assert _final_array([7, 3, 5, 1, 9]) == [1, 3, 5, 7, 9]


def test_empty_array():
    assert _final_array([]) == []


def test_single_element():
    assert _final_array([11]) == [11]


def test_initial_state():
    steps = _collect_steps([3, 2, 1])
    first_step = steps[0]

    assert first_step[0] == [3, 2, 1]
    assert first_step[1] == (0, 2)
    assert first_step[2] == ()
    assert first_step[3] == ()
    assert first_step[4] == 1
    assert first_step[5] == 0


def test_with_duplicates():
    assert _final_array([4, 2, 4, 1, 3]) == [1, 2, 3, 4, 4]


def test_negative_numbers():
    assert _final_array([-2, 5, 0, -1]) == [-2, -1, 0, 5]


def test_original_array_unchanged():
    original = [5, 4, 3]
    copy = original.copy()
    _collect_steps(original)
    assert original == copy


def test_tuple_structure():
    for step in _collect_steps([3, 2, 1]):
        array_state, comparing, swapped, sorted_idx, comparisons, swaps = step
        assert isinstance(array_state, list)
        assert isinstance(comparing, tuple)
        assert isinstance(swapped, tuple)
        assert isinstance(sorted_idx, tuple)
        assert isinstance(comparisons, int)
        assert isinstance(swaps, int)


def test_sorted_indices_final():
    steps = _collect_steps([3, 2, 1])
    assert steps[-1][3] == (0, 1, 2)


def test_comparisons_counter_only_increases():
    steps = _collect_steps([8, 4, 7, 3, 5])
    comparisons_values = [step[4] for step in steps]
    assert comparisons_values[0] >= 0
    assert all(curr >= prev for prev, curr in zip(comparisons_values, comparisons_values[1:]))


def test_swaps_counter_only_increases():
    steps = _collect_steps([9, 1, 5, 3, 7])
    swaps_values = [step[5] for step in steps]
    assert swaps_values[0] >= 0
    assert all(curr >= prev for prev, curr in zip(swaps_values, swaps_values[1:]))


def test_sorted_indices_progress():
    values = [10, 7, 8, 9, 1, 5]
    steps = _collect_steps(values)
    sorted_lengths = [len(step[3]) for step in steps]
    assert all(curr >= prev for prev, curr in zip(sorted_lengths, sorted_lengths[1:]))
    assert sorted_lengths[-1] == len(values)


def run_all_tests():
    tests = [
        test_basic_sorting,
        test_empty_array,
        test_single_element,
    test_initial_state,
        test_with_duplicates,
        test_negative_numbers,
        test_original_array_unchanged,
        test_tuple_structure,
        test_sorted_indices_final,
        test_comparisons_counter_monotonic,
        test_swaps_counter_monotonic,
        test_sorted_indices_progress,
    ]

    passed = 0
    failed = 0

    print("=" * 60)
    print("Running Quick Sort Tests")
    print("=" * 60)

    for test in tests:
        try:
            test()
            print(f"✅ {test.__name__} passed")
            passed += 1
        except AssertionError as exc:
            print(f"❌ {test.__name__} FAILED: {exc}")
            failed += 1
        except Exception as exc:
            print(f"❌ {test.__name__} ERROR: {exc}")
            failed += 1

    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 60)


if __name__ == "__main__":
    run_all_tests()
