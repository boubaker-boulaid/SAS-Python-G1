from random import randint

number_to_guess = randint(1,100)

tries = 0

while True:
    user_guess = int(input('Guess a number between 1 and 100 :'))
    tries += 1
    if user_guess < number_to_guess:
        print('yours is smaller')
    elif user_guess > number_to_guess:
        print('yours is bigger')
    else:
        break

print(f'Bravoo you win in {tries} tries')