from functools import reduce, partial
import time
from typing import Iterable


# 1. Декоратор логування викликів
#Опис. Розробити декоратор log_calls, який друкує ім’я функції, аргументи/іменовані аргументи та результат.

def log_calls(func):
    def wrapper(*args, **kwargs):
        args_str = ", ".join(map(str, args))
        kwargs_str = ", ".join(f"{k}={v}" for k, v in kwargs.items())
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))

        print(f"→ {func.__name__}({all_args})")
        result = func(*args, **kwargs)
        print(f"← {func.__name__} = {result}")
        return result
    return wrapper

# 2. Декоратор вимірювання часу виконання
#Опис. Декоратор timeit міряє та друкує час виконання функції в мс.

def timeit(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = (time.time() - start) * 1000
        print(f"{func.__name__} took {elapsed:.2f} ms")
        return result
    return wrapper

# 3. Перевірка сильного пароля
#Опис. Написати валідатор: довжина ≥ 8, є велика літера, є мала, є цифра, є спецсимвол.

def is_strong_password(s: str) -> bool:
    has_upper = any(c.isupper() for c in s)
    has_lower = any(c.islower() for c in s)
    has_digit = any(c.isdigit() for c in s)
    has_special = any(not c.isalnum() for c in s)
    return len(s) >= 8 and has_upper and has_lower and has_digit and has_special

# 4. Чи всі значення приблизно рівні?
#Опис. Перевірити, що всі елементи відрізняються від першого не більше ніж на tol.

def all_close(xs: Iterable[float], tol: float = 1e-6) -> bool:
    xs_list = list(xs)
    if not xs_list:
        return True
    first = xs_list[0]
    return all(abs(x - first) <= tol for x in xs_list)

# 5. Є хоч одне просте число?
#Опис. Перевір наявність принаймні одного простого числа.
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % i for i in range(2, int(n ** 0.5) + 1))

def has_prime(nums: Iterable[int]) -> bool:
    return any(map(lambda x: is_prime(x), nums))


# 6. Масштабування та зсув
#Опис. Для кожного елемента x обчислити scale * x + shift.

def scale_and_shift(xs: Iterable[float], scale: float, shift: float) -> list[float]:
    return list(map(lambda x: scale * x + shift, xs))

# 7. Фільтрація e-mail
#Опис. Залишити лише «схожі на e-mail» рядки (дуже спрощено: містять @ і крапку після @).

def filter_emails(items: Iterable[str]) -> list[str]:
    return list(filter(lambda s: "@" in s and "." in s.split("@")[-1], items))

# 8. Частотний словник символів
#Опис. Побудувати словник char -> count для рядка.

def char_hist(s: str) -> dict[str, int]:
    return reduce(lambda acc, c: acc | {c: acc.get(c, 0) + 1}, s, {})

# 9. Топ-K студентів
#Опис. Повернути імена топ-K студентів за спаданням score. За рівності — за ім’ям зростаюче.

def top_k(students: list[dict[str, int | str]], k: int) -> list[str]:
    sorted_students = sorted(
        students,
        key=lambda st: (-st["score"], st["name"])
    )
    return [s["name"] for s in sorted_students[:k]]

# 10. Мін-макс нормалізація
#Опис. Мін-макс нормалізація до [0,1]; якщо всі значення однакові — повернути нулі.

def minmax_scale(xs: list[float]) -> list[float]:
    if len(xs) == 0 or all_close(xs):
        return [0.0] * len(xs)

    mn, mx = min(xs), max(xs)
    if mn == mx:
        return [0.0] * len(xs)

    return list(map(lambda x: (x - mn) / (mx - mn), xs))


@log_calls
def add(a: int, b: int) -> int:
    return a + b

@timeit
def slow(n: int) -> int: 
    time.sleep(0.05)
    return n * n


def main():
    print("\n№1 Логування викликів")
    add(2, 3)

    print("\n№2 Timeit")
    print(slow(10))

    print("\n№3 Сильний пароль")
    print(is_strong_password("Qwerty12!"))
    print(is_strong_password("qwerty12"))

    print("\n№4 All close")
    print(all_close([1.0, 1.0000005, 0.9999999], tol=1e-5))
    print(all_close([1.0, 1.1], tol=1e-3))

    print("\n№5 Has prime")
    print(has_prime([4, 6, 8, 9]))
    print(has_prime([4, 6, 7, 9, 10]))

    print("\n№6 Scale and shift")
    print(scale_and_shift([1, 2, 3], 2.0, -1.0))

    print("\n№7 Filter emails")
    emails = ["a@b.com", "wrong@", "x@y", "john.doe@mail.org"]
    print(filter_emails(emails))

    print("\n№8 Char histogram")
    print(char_hist("aba c"))

    print("\n№9 Top-K students")
    students = [{"name": "Ann", "score": 90},
                {"name": "Bob", "score": 95},
                {"name": "Ada", "score": 95}]
    print(top_k(students, 2))

    print("\n№10 Min-max scaling")
    print(minmax_scale([10, 20, 30]))
    print(minmax_scale([5, 5, 5]))


if __name__ == "__main__":
    main()
