def longest_increasing_run(numbers):
    if not numbers:
        return 0

    max_len = 1
    run_len = 1

    for idx in range(1, len(numbers)):
        if numbers[idx] > numbers[idx - 1]:
            run_len += 1
            if run_len > max_len:
                max_len = run_len
        else:
            run_len = 1

    return max_len


assert longest_increasing_run([1, 3, 2, 4, 6, 0]) == 3
assert longest_increasing_run([1, 2, 2, 3]) == 2
assert longest_increasing_run([5, 4, 3]) == 1
assert longest_increasing_run([-4, -2, 0, 3]) == 4
assert longest_increasing_run([7]) == 1
assert longest_increasing_run([]) == 0