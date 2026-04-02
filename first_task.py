def caching_fibonacci():
    cache = {} #порожній словник cache

    def fibonacci(n):
        if n in cache:
            return cache[n]
        if n <= 1:
            cache[n] = n
        else:
            cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci   # повернення функції, а не її виклик

# Використання:
fib = caching_fibonacci()   # отримуємо функцію fibonacci
print(fib(10))              # викликаємо її з аргументом 10