from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):

    result = 0
    if n < 2:
        result = n
    else:
        result = fibonacci(n - 1) + fibonacci(n - 2)

    return result



