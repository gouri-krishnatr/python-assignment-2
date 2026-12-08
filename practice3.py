def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def primes_in_range(a, b):
    primes = []

    for num in range(a, b + 1):
        if is_prime(num):
            primes.append(num)

    return primes


print(primes_in_range(10, 30))
print(primes_in_range(24, 28))