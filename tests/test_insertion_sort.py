"""
Test suite for the insertion_sort generator.
Ensures the algorithm yields correct steps and final results.
"""

from algorithms.insertion_sort import insertion_sort


def _collect_steps(values):
    steps = list(insertion_sort(values))
    assert steps, "insertion_sort yielded no steps"
    return steps


def _final_state(values):
    steps = _collect_steps(values)
    return steps, steps[-1]


def _final_array(values):
    _, final_step = _final_state(values)
    return final_step[0]


def test_basic_sorting():
    arr = [5, 2, 4, 6, 1, 3]
    assert _final_array(arr) == [1, 2, 3, 4, 5, 6]


def test_empty_array():
    assert _final_array([]) == []


def test_single_element():
    assert _final_array([42]) == [42]


def test_initial_state():
    steps = _collect_steps([3, 2, 1])
    first_step = steps[0]

    assert first_step[0] == [3, 2, 1]
    assert first_step[1] == (0, 1)
    assert first_step[2] == ()
    assert first_step[3] == (0, 1)
    assert first_step[4] == 1
    assert first_step[5] == 0


def test_preserves_duplicates():
    assert _final_array([3, 3, 2, 1, 2]) == [1, 2, 2, 3, 3]


def test_negative_numbers():
    assert _final_array([0, -5, 10, -3]) == [-5, -3, 0, 10]


def test_original_array_unchanged():
    original = [4, 3, 2, 1]
    copy = original.copy()
    _collect_steps(original)
    assert original == copy, "Original array should remain unchanged"


def test_tuple_structure():
    steps = _collect_steps([3, 1, 2])
    for array_state, comparing, swapped, sorted_idx, comparisons, swaps in steps:
        assert isinstance(array_state, list)
        assert isinstance(comparing, tuple)
        assert isinstance(swapped, tuple)
        assert isinstance(sorted_idx, tuple)
        assert isinstance(comparisons, int)
        assert isinstance(swaps, int)


def test_sorted_indices_final():
    steps = _collect_steps([3, 2, 1])
    *_, final_step = steps
    assert final_step[3] == (0, 1, 2)


def test_comparisons_counter_monotonic():
    steps = _collect_steps([9, 4, 7, 3])
    comparisons_values = [step[4] for step in steps]
    assert comparisons_values[0] >= 0
    assert all(curr >= prev for prev, curr in zip(comparisons_values, comparisons_values[1:]))


def test_swaps_counter_monotonic():
    steps = _collect_steps([5, 1, 4, 2, 8])
    swaps_values = [step[5] for step in steps]
    assert swaps_values[0] >= 0
    assert all(curr >= prev for prev, curr in zip(swaps_values, swaps_values[1:]))


def test_sorted_indices_progress():
    values = [8, 2, 7, 3, 6]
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
        test_preserves_duplicates,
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
    print("Running Insertion Sort Tests")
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
