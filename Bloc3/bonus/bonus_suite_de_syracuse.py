nombre = int(input('Départ :'))
etapes = 0
maximum = nombre

while nombre != 1:
    if (nombre % 2 == 0) :
        nombre //= 2
        etapes += 1
    else:
        nombre = (nombre * 3) + 1
        etapes += 1

    if nombre > maximum:
        maximum = nombre

print(f'{etapes} étapes, maximum {maximum}')