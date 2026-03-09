

def input_until_lucky(lucky_numbers: tuple) -> int:
    users_guess = 0
    guess = None
    while True:
        try:
            guess = int(input("Guess a number: "))
        except ValueError:
            print("Variable not a digit")
            continue

        users_guess += 1
        if guess in lucky_numbers:
            return users_guess


print(input_until_lucky((17, 131, 46)))

