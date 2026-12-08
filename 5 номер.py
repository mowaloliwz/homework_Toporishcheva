class StackIterator:
    def __init__(self, items):
        self.items = items
        self.index = len(items) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < 0:
            raise StopIteration
        self.index -= 1
        return self.items[self.index + 1]

class Stack:
    def __init__(self, items=()):
        self.items = list(items)

    def push(self, value):
        self.items.append(value)

    def peek(self):
        if not self.items:
            raise IndexError("пустой стек")
        return self.items[-1]

    def pop(self):
        if not self.items:
            raise IndexError("пустой стек")
        return self.items.pop()

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return bool(self.items)

    def __contains__(self, value):
        return value in self.items

    def __repr__(self):
        return f"Stack({repr(self.items)})"

    def __iter__(self):
        return StackIterator(self.items)

s = Stack([1, 2, 3])
assert len(s) == 3
assert bool(s) is True
assert s.peek() == 3
assert s.push(4) is None
assert s.pop() == 4
assert list(s) == [3, 2, 1]
assert list(s) == [3, 2, 1]
assert len(s) == 3
assert 2 in s
assert 9 not in s
assert repr(s) == "Stack([1, 2, 3])"

first = iter(s)
second = iter(s)
assert iter(first) is first
assert next(first) == 3
assert next(first) == 2
assert next(second) == 3
assert next(first) == 1

try:
    next(first)
except StopIteration:
    pass
else:
    raise AssertionError("Итератор должен закончиться")

empty = Stack()
assert not empty
assert list(empty) == []
for operation in (empty.pop, empty.peek):
    try:
        operation()
    except IndexError:
        pass
    else:
        raise AssertionError("Для пустого стека нужен IndexError")

source = [10, 20]
copy = Stack(source)
source.append(30)
assert list(copy) == [20, 10]
