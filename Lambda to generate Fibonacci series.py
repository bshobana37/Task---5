fib = lambda n: [0, 1] if n == 2 else [0, 1] + [0]*(n-2)

def fibonacci(n):
    seq = fib(n)
    for i in range(2, n):
        seq[i] = seq[i-1] + seq[i-2]
    return seq

print(fibonacci(10))
