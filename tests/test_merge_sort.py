"""
Test suite for the merge_sort generator.
Validates merge sort yields correct sequences and metadata.
"""

from algorithms.merge_sort import merge_sort


def _collect_steps(values):
    steps = list(merge_sort(values))
    assert steps, "merge_sort yielded no steps"
    return steps


def _final_array(values):
    steps = _collect_steps(values)
    return steps[-1][0]


def test_basic_sorting():
    assert _final_array([4, 1, 3, 2]) == [1, 2, 3, 4]


def test_empty_array():
    assert _final_array([]) == []


def test_single_element():
    assert _final_array([9]) == [9]


def test_initial_state():
    steps = _collect_steps([3, 2, 1])
    first_step = steps[0]

    assert first_step[0] == [3, 2, 1]
    assert first_step[1] == ()
    assert first_step[2] == ()
    assert first_step[3] == (0,)
    assert first_step[4] == 0
    assert first_step[5] == 0


def test_with_duplicates():
    assert _final_array([2, 2, 1, 3, 3]) == [1, 2, 2, 3, 3]


def test_negative_numbers():
    assert _final_array([0, -4, 5, -1]) == [-4, -1, 0, 5]


def test_already_sorted_input():
    values = [1, 2, 3, 4, 5]
    steps = _collect_steps(values)
    assert steps[0][0] == values  # No mutation before sorting starts
    assert steps[-1][0] == values  # Still sorted and identical


def test_reverse_sorted_input():
    values = [5, 4, 3, 2, 1]
    steps = _collect_steps(values)
    assert steps[-1][0] == [1, 2, 3, 4, 5]
    assert steps[-1][3] == tuple(range(len(values)))


def test_original_array_unchanged():
    original = [5, 3, 1, 4, 2]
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


def test_comparisons_monotonic_with_highlights():
    steps = _collect_steps([4, 1, 3, 2])
    previous = 0
    for _, comparing, _, _, comparisons, _ in steps:
        assert comparisons >= previous
        if comparisons > previous:
            assert comparing, "Comparisons should only increase on comparison steps"
        previous = comparisons


def test_swaps_monotonic_with_markers():
    steps = _collect_steps([3, 1, 4, 2])
    previous = 0
    for _, _, swapped, _, _, swaps in steps:
        assert swaps >= previous
        if swaps > previous:
            assert swapped, "Swaps should only increase when an index is flagged as swapped"
        previous = swaps


def test_sorted_indices_progress():
    values = [8, 3, 7, 4, 2, 6, 5, 1]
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
        test_already_sorted_input,
        test_reverse_sorted_input,
        test_original_array_unchanged,
        test_tuple_structure,
        test_sorted_indices_final,
        test_comparisons_monotonic_with_highlights,
        test_swaps_monotonic_with_markers,
        test_sorted_indices_progress,
    ]

    passed = 0
    failed = 0

    print("=" * 60)
    print("Running Merge Sort Tests")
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
