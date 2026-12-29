volume = float(input('Volume en m³ : '))

if volume < 0:
    print('le volume ne peut pas etre negatif')
else:
    if volume <= 6:
        prix = volume * 2
    elif volume <= 20:
        prix = 6 * 2 + (volume - 6) * 5
    else:
        prix = 6 * 2 + 14 * 5 + (volume - 20) * 8
    print(f'À payer : {prix:.2f} DH')
