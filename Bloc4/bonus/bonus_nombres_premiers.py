def est_premier(n):
    
    for i in range(2, int(n / 2) + 1):
        if (n % i == 0):
            return False

    return n > 1

print(est_premier(97))
print(est_premier(91))


def compter_premiers(n):
    counter = 0
    for i in range(n):
        if est_premier(i):
            # print(i, est_premier(i))
            counter += 1

    return counter

print(compter_premiers(100))