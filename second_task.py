from typing import Callable
from collections import deque

def sum_profit(text: str, func: Callable):
    return sum(func(text))

def generator_numbers(text: str):
    word = deque(text.split())
    word.popleft() # видалення першого та останнього елементу черги
    word.pop()
    for word in word:
        try:
            yield float(word)  # знаходимо числа у рядку перетворюючи слово у десяткове число
        except ValueError:
            continue
    return generator_numbers

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
