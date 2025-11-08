import random
import time
from collections import OrderedDict
from typing import List


# ── Генератор запитів ───────────────────────────────────────────
def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [
        (random.randint(0, n // 2), random.randint(n // 2, n - 1))
        for _ in range(hot_pool)
    ]
    queries = []
    for _ in range(q):
        if random.random() < p_update:  # ~3% — Update
            idx = random.randint(0, n - 1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:  # ~97% — Range
            if random.random() < p_hot:  # 95% — «гарячі» діапазони
                left, right = random.choice(hot)
            else:  # 5% — випадкові
                left = random.randint(0, n - 1)
                right = random.randint(left, n - 1)
            queries.append(("Range", left, right))
    return queries


# ── LRUCache (ємність K=1000) ─────────────────────────────────────────────
class LRUCache:
    def __init__(self, capacity: int = 1000):
        self.capacity = capacity
        self._od = OrderedDict()

    def get(self, key):
        if key not in self._od:
            return -1
        self._od.move_to_end(key, last=True)
        return self._od[key]

    def put(self, key, value):
        if key in self._od:
            self._od.move_to_end(key, last=True)
        self._od[key] = value
        if len(self._od) > self.capacity:
            self._od.popitem(last=False)

    def keys(self):
        return self._od.keys()

    def delete(self, key):
        if key in self._od:
            del self._od[key]


def range_sum_no_cache(array: List[int], left: int, right: int) -> int:
    return sum(array[left : right + 1])


def update_no_cache(array: List[int], index: int, value: int) -> None:
    array[index] = value


def range_sum_with_cache(
    array: List[int], left: int, right: int, cache: LRUCache
) -> int:
    key = (left, right)
    val = cache.get(key)
    if val != -1:
        return val
    s = sum(array[left : right + 1])
    cache.put(key, s)
    return s


def update_with_cache(
    array: List[int], index: int, value: int, cache: LRUCache
) -> None:
    array[index] = value
    for k in list(cache.keys()):  # лінійна інвалідація по ключах
        L, R = k
        if L <= index <= R:
            cache.delete(k)


# ── Вимірювання часу для N=100_000, Q=50_000 ─────────────────────────────
if __name__ == "__main__":
    N = 100_000
    Q = 50_000
    array0 = [random.randint(1, 100) for _ in range(N)]
    queries = make_queries(N, Q)

    # без кешу
    arr1 = array0[:]
    t0 = time.perf_counter()
    for q in queries:
        if q[0] == "Range":
            _, L, R = q
            range_sum_no_cache(arr1, L, R)
        else:
            _, idx, val = q
            update_no_cache(arr1, idx, val)
    t1 = time.perf_counter()

    # з кешем
    arr2 = array0[:]
    cache = LRUCache(1000)
    t2 = time.perf_counter()
    for q in queries:
        if q[0] == "Range":
            _, L, R = q
            range_sum_with_cache(arr2, L, R, cache)
        else:
            _, idx, val = q
            update_with_cache(arr2, idx, val, cache)
    t3 = time.perf_counter()

    no_cache = t1 - t0
    with_cache = t3 - t2
    speedup = no_cache / with_cache if with_cache > 0 else float("inf")

    print(f"Без кешу : {no_cache:6.2f} c")
    print(f"LRU-кеш  : {with_cache:6.2f} c  (прискорення ×{speedup:0.2f})")
