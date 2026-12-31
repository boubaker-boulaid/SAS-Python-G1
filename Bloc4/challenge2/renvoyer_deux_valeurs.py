def calculation(a, b):
    return a + b, a-b

somme1, difference1 = calculation(12,5)
somme2, difference2 = calculation(5, 12)

assert somme1 == 17
assert difference1 == 7

assert somme2 == 17
assert difference2 == -7    

print('SUCCESS')