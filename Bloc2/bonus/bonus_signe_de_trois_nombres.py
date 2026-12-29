nombre1 = float(input('a :'))
nombre2 = float(input('b :'))
nombre3 = float(input('c :'))

count_negatif = 0

if nombre1 != 0 and nombre2 != 0 and nombre3 != 0:
    if nombre1 < 0:
        count_negatif += 1

    if nombre2 < 0:
        count_negatif += 1

    if nombre3 < 0:
        count_negatif += 1

    print(f"{'Produit positif' if count_negatif == 0 or count_negatif == 2  else 'Produit négatif'} # Result {nombre1 * nombre2 * nombre3}")
else:
      print('Produit nul')