hauteur = int(input('Hauteur :'))
x = 1

for i in range(1, hauteur + 1):
    print(' ' * (hauteur - i) + '*' * x )
    x += 2
