def factorielle(n):
    fac = 1
    for i in range(1, n + 1):
        fac *= i

    return fac

assert factorielle(0) == 1
assert factorielle(5) == 120
print('SUCCESS', factorielle(0), factorielle(5))

def est_carre_parfait(n):
    i = 0
    while i <= (n / 2) :
        if i * i == n :
            return True

        i += 1

    return False if n != 1 else True

assert est_carre_parfait(49) == True
assert est_carre_parfait(50) == False
print('SUCCESS', est_carre_parfait(49), est_carre_parfait(50))

