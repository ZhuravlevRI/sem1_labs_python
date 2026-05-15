import random


def bubble_sort(a: list[int]) -> list[int]:
    unsorted = True
    while unsorted:
        unsorted = False
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                unsorted = True
                break

    return a


def quick_sort(a: list[int]) -> list[int]:
    if len(a) <= 1:
        return a

    pivot = random.choice(a)
    lesser, equal, greater = [], [], []
    for elem in a:
        if elem < pivot:
            lesser.append(elem)
        elif elem > pivot:
            greater.append(elem)
        else:
            equal.append(elem)

    return quick_sort(lesser) + equal + quick_sort(greater)


def count_sort(a: list[int]) -> list[int]:
    if len(a) <= 1:
        return a

    min_a, max_a = min(a), max(a)
    counter = [0] * (max_a - min_a + 1)
    for i in range(len(a)):
        counter[a[i] - min_a] += 1

    res = []
    for i in range(len(counter)):
        res += [i + min_a] * counter[i]

    return res


def radix_sort(a: list[int]) -> list[int]:
    if len(a) <= 1:
        return a

    a = list(map(str, a))
    n = len(max(a, key=len))
    a = list(map(lambda x: x.zfill(n), a))

    for i in range(n):
        res = [[], [], [], [], [], [], [], [], [], []]
        for j in range(len(a)):
            res[int(a[j][-1 - i])].append(a[j])
        a = []
        for j in res:
            a += j

    return list(map(int, a))


def bucket_sort(a: list[float], buckets: int | None = None) -> list[float]:
    if buckets is None:
        buckets = 1000

    bucket_list = [[] for _ in range(buckets)]

    for elem in a:
        bucket_list[int(elem * buckets)].append(elem)

    res = []
    for bucket in bucket_list:
        res += quick_sort(bucket)

    return res


def heap_sort(a: list[int]) -> list[int]:
    start = len(a) // 2
    end = len(a)
    while end > 1:
        if start > 0:
            start -= 1
        else:
            end -= 1
            t = a[0]
            a[0] = a[end]
            a[end] = t

        root = start
        while (2 * root + 1) < end:
            child = 2 * root + 1
            if child + 1 < end and a[child] < a[child + 1]:
                child += 1
            if a[root] < a[child]:
                t = a[child]
                a[child] = a[root]
                a[root] = t

                root = child
            else:
                break

    return a
