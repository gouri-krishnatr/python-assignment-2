def power(base, exp):
    # Base case
    if exp == 0:
        return 1

    # Recursive case
    return base * power(base, exp - 1)


print(power(2, 5))
print(power(5, 0))
print(power(3, 4))