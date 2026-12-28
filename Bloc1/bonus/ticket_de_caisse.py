article = input('Article :')
prix = float(input('Prix :'))
quantite = int(input('Quantité :'))
remise = int(input('Remise en % :'))

total = quantite * prix
remise = (total * remise) / 100
payer = total - remise

print(f"{quantite} x {article}")
print(f"Total : {total:.2f} DH")
print(f"Remise : {remise:.2f} DH")
print(f"À payer : {payer:.2f} DH")