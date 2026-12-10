# составить спсок чисел фибоначчи
n = int(15)

if n <= 0:
    fib = []
elif n == 1:
    fib = [0]
else:
    fib = [0, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])

print(fib)