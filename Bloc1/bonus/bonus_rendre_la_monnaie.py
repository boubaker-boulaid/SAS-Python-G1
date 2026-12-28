monaine = int(input('Monnaie à rendre :'))

compte_billets_50 = monaine // 50
rest = monaine % 50

compte_billets_20 = rest // 20
rest = rest % 20

compte_billets_10 = rest // 10
rest = rest % 10

compte_billets_5 = rest // 5
rest = rest % 5

compte_billets_2 = rest // 2
rest = rest % 2

compte_billets_1 = rest // 1
restj = rest % 1


print(f"Billets de 50 {compte_billets_50}")
print(f"Billets de 20 {compte_billets_20}")
print(f"Pièces de 10 {compte_billets_10}")
print(f"Pièces de 5 {compte_billets_5}")
print(f"Pièces de 2 {compte_billets_2}")
print(f"Pièces de 1 {compte_billets_1}")