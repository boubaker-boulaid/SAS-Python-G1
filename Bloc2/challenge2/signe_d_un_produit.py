nombre1 = float(input('Premier nombre :'))
nombre2 = float(input('Deuxième nombre :'))

if nombre1 != 0 and nombre2 != 0:
    print(f"{'Produit négatif' if (nombre1 < 0) != (nombre2 < 0)  else 'Produit positif'} # Result {nombre1 * nombre2}")
else:
    print('Produit nul')
