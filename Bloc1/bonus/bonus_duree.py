duree_secondes = int(input('Durée en secondes :'))

nomber_heures = duree_secondes // 3600
rest_duree_secondes = duree_secondes % 3600

nomber_minutes = rest_duree_secondes // 60
rest_duree_secondes = rest_duree_secondes % 60

print(f"{nomber_heures} h {nomber_minutes:02d} min {rest_duree_secondes:02d} s")
