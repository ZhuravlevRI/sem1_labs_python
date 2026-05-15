import pytest
from sort import bubble_sort, quick_sort, count_sort, radix_sort, bucket_sort, heap_sort

sorts = [bubble_sort, quick_sort, count_sort, radix_sort, heap_sort]


def test_all_except_bucket():
    for func in sorts:
        assert func([]) == []
        assert func([1]) == [1]
        assert func([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
        assert func([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
        assert func([4, 1, 3, 7, 5, 6, 8, 2]) == [1, 2, 3, 4, 5, 6, 7, 8]
        assert func([3, 3, 3, 1, 2, 2]) == [1, 2, 2, 3, 3, 3]


def test_empty_list_bucket():
    assert bucket_sort([]) == []


def test_single_element_bucket():
    assert bucket_sort([0.5]) == [0.5]


def test_sorted_list_bucket():
    assert bucket_sort([0.1, 0.2, 0.3, 0.4, 0.5]) == [0.1, 0.2, 0.3, 0.4, 0.5]


def test_reverse_sorted_bucket():
    assert bucket_sort([0.9, 0.8, 0.7, 0.6, 0.5]) == [0.5, 0.6, 0.7, 0.8, 0.9]


def test_unsorted_list_bucket():
    assert bucket_sort([0.3, 0.1, 0.4, 0.1, 0.5, 0.9, 0.2]) == [0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.9]


def test_duplicate_elements_bucket():
    assert bucket_sort([0.3, 0.3, 0.3, 0.1, 0.2, 0.2]) == [0.1, 0.2, 0.2, 0.3, 0.3, 0.3]


def test_custom_buckets():
    assert bucket_sort([0.3, 0.1, 0.4, 0.1, 0.5, 0.9, 0.2], buckets=5) == [0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.9]


from stack import Stack


def test_init():
    stack = Stack()
    assert stack.is_empty() == True
    assert len(stack) == 0


def test_push_single():
    stack = Stack()
    stack.push(1)
    assert stack.is_empty() == False
    assert len(stack) == 1
    assert stack.peek() == 1
    assert stack.min() == 1


def test_push_multiple():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert len(stack) == 3
    assert stack.peek() == 3
    assert stack.min() == 1


def test_push_duplicates():
    stack = Stack()
    stack.push(1)
    stack.push(1)
    stack.push(1)
    assert len(stack) == 3
    assert stack.peek() == 1
    assert stack.min() == 1


def test_pop_single():
    stack = Stack()
    stack.push(1)
    assert stack.pop() == 1
    assert stack.is_empty() == True
    assert len(stack) == 0


def test_pop_multiple():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert stack.pop() == 3
    assert len(stack) == 2
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert len(stack) == 1
    assert stack.peek() == 1
    assert stack.pop() == 1
    assert stack.is_empty() == True


def test_pop_empty_stack():
    stack = Stack()
    with pytest.raises(Stack.StackError) as e:
        stack.pop()
    assert "Unable to pop, the stack is empty" in str(e.value)


def test_peek_empty_stack():
    stack = Stack()
    with pytest.raises(Stack.StackError) as e:
        stack.peek()
    assert "Unable to peek, the stack is empty" in str(e.value)
