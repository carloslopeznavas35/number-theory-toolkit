primes = []

for p in range(2, 20000):
    s = 2
    is_prime = True

    while s <= p // 2:
        if p % s == 0:
            is_prime = False
            break
        s += 1

    if is_prime:
        primes.append(p)

print(primes)