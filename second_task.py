from typing import Callable

def sum_profit(text: str, func: Callable):
    return sum(func(text))

def generator_numbers(text: str):
    for word in text.split(): # перебираємо усі слова у рядку
        try:
            yield float(word) # знаходимо числа у рядку перетворюючи слово у десяткове число
        except ValueError:
            continue
    return generator_numbers

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
