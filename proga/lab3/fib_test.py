def func(n):
    if n < 2:
        return n
    return func(n-1) + func(n-2)

print(func(20))