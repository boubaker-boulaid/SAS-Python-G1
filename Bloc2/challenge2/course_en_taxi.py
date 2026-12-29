prix = float(input('Prix au compteur :'))

if prix > 0 :
    heure = int(input('Heure (0 à 23) :'))

    if 0 <= heure < 24 :
        print(f"À payer : {prix * 1.5 if heure <= 6 or heure >= 20 else prix} DH")
    else:
        print('Heure doit etre entre 0 et 24')       
else:
    print('le prix doit etre positive !')



