def move_zeros(numbers):
    output = []
    zeros_total = 0

    for value in numbers:
        if value != 0:
            output.append(value)
        else:
            zeros_total += 1

    for _ in range(zeros_total):
        output.append(0)

    return output
assert move_zeros([0, 3, 0, -1, 5]) == [3, -1, 5, 0, 0]
assert move_zeros([1, 2, 3]) == [1, 2, 3]
assert move_zeros([0, 0]) == [0, 0]
assert move_zeros([-2, 0, -2, 0]) == [-2, -2, 0, 0]
assert move_zeros([]) == []

source = [0, 1, 0]
result = move_zeros(source)
assert source == [0, 1, 0]
assert result is not source