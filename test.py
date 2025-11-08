# fixed window examples
def max_sum_fixed_window(arr, k):
    current_sum = sum(arr[:k])  # Сума для першого вікна
    max_sum = current_sum

    for i in range(k, len(arr)):
        current_sum += arr[i] - arr[i - k]  # Додаємо новий елемент і видаляємо старий
        max_sum = max(max_sum, current_sum)

    return max_sum


if __name__ == "__main__":
    # Приклад використання
    arr = [3, 4, 1, 5, 6, 2, 6]
    k = 3
    max_sum = max_sum_fixed_window(arr, k)
    print(f"Максимальна сума у фіксованому вікні: {max_sum}")


# sliding window examples
def longest_unique_substring(s):
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])  # Видаляємо символ з лівого боку вікна
            left += 1
        char_set.add(s[right])  # Додаємо символ з правого боку вікна
        max_length = max(max_length, right - left + 1)

    return max_length


if __name__ == "__main__":
    print(longest_unique_substring("abcabcbb"))

    arr = [2, 4, 6, 8, 10, 12]
k = 3

# Сначала считаем сумму первых k элементов
window_sum = sum(arr[:k])
print(window_sum)

# Потом "скользим" по массиву
for i in range(k, len(arr)):
    # вычитаем элемент, который "вышел" из окна,
    # и добавляем новый, который "вошёл"
    window_sum += arr[i] - arr[i - k]
    print(window_sum)


# Token Bucket example

import time


class TokenBucket:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity
        self.last_refill_time = time.monotonic()

    def refill(self):
        now = time.monotonic()  # Поточний час
        elapsed = now - self.last_refill_time
        new_tokens = elapsed * self.refill_rate
        self.tokens = min(self.capacity, self.tokens + new_tokens)
        self.last_refill_time = now

    def consume(self, num_tokens):
        self.refill()
        if self.tokens >= num_tokens:
            self.tokens -= num_tokens
            return True
        return False


if __name__ == "__main__":
    bucket = TokenBucket(capacity=10, refill_rate=2)  # 10 токенів, 2 токени/с

    for i in range(20):
        if bucket.consume(3):  # Спроба спожити 3 токени
            print(f"Запит {i + 1}: дозволено")
        else:
            print(f"Запит {i + 1}: відхилено")
        time.sleep(0.5)  # Затримка між запитами


# LeakyBucket

import time


class LeakyBucket:
    def __init__(self, capacity, leak_rate):
        self.capacity = capacity
        self.leak_rate = leak_rate
        self.current_level = 0
        self.last_check_time = time.monotonic()

    def leak(self):
        now = time.monotonic()
        elapsed = now - self.last_check_time
        leaked_amount = elapsed * self.leak_rate
        self.current_level = max(0, self.current_level - leaked_amount)
        self.last_check_time = now

    def add(self, amount):
        self.leak()
        if self.current_level + amount <= self.capacity:
            self.current_level += amount
            return True
        return False


if __name__ == "__main__":
    leaky_bucket = LeakyBucket(capacity=10, leak_rate=2)

    for i in range(15):
        if leaky_bucket.add(3):
            print(f"Запит {i + 1}: дозволено")
        else:
            print(f"Запит {i + 1}: відхилено через переповнення")
        time.sleep(0.5)
