count = 0

def fib(n):
    global count
    count = count + 1

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fib(n - 1) + fib(n - 2)


# First 8 Fibonacci numbers
result = []

for i in range(8):
    result.append(fib(i))

print(result)

# Reset counter
count = 0

answer = fib(4)

print("fib(4) =", answer, "using", count, "calls")