import random
import sys

def corrector(var, op_1, op_2):
    while True:
        temp=str(var)
        if temp.lower()==op_1 or temp.lower()==op_2:
            break
        else:
            print(f'Please answer from {op_1} or {op_2}')
            var=input("Please choose again: ")
    return var.lower()

def internal():
    global range_upper
    global range_lower
    global value
    global assistance
    global guess
    global guess_count
    global plays
    range_perm_i=input(f'Okay {name}, range for this can be:-\n' \
    "1. Default(1 to 10)\n" \
    "2. Custom\n" \
    "So, 1 or 2?: ")
    range_perm_f=int(corrector(range_perm_i, '1', '2'))
    if range_perm_f==1:
        range_lower=1
        range_upper=10
    else:
        while True:    
            try:
                range_lower=int(input("Ok then. Enter the lower limit of your range: "))
            except ValueError:
                print("Please enter an integer only.")
            else:
                break
        while True:    
            try:
                range_upper=int(input("Now, Enter the upper limit of your range: "))
            except ValueError:
                print("Enter an integer only!")
            else:
                break
    if range_upper<range_lower:
        range_upper, range_lower = range_lower, range_upper
    temp=input("Do you require assistance while guessing?(Rcommended for big ranges): ")
    assistance=corrector(temp, "yes", "no")
    value=random.randint(range_lower, range_upper)
    guess_count=0
    plays+=1
    guess=input("Enter your guess: ")
    
def guess_processing():
    global guess
    global reset_caught
    global range_upper
    global range_lower
    reset_caught=False
    if guess.lower()=="end":
        sys.exit("The game is exited.")
    elif guess.lower()=="reset":
        reset_caught=True
    else:
        try:
            int(guess)
        except ValueError:
            print("Enter a valid input!")
            guess=input("Enter your guess: ")
            if type(guess)!=int:
                guess_processing()
        else:
            guess=int(guess)

def guess_counter(boolean):
    global guess_count
    global guess_arr
    guess_count+=1
    if boolean==1:
        guess_arr.append(guess_count-1)
    

print("Welcome to Guess the Number Game!")

while True:
    name_perm_i=input("May I know your name?(yes/no) ")
    name_perm_f= corrector(name_perm_i, 'yes', 'no')
    if name_perm_f.lower()=="yes":
        name=input("Great!\n" \
        "Then tell us your name: ")
    else:
        name="Player"
    break

guess_arr=[]
plays=-1
internal()

while True:
    guess_processing()
    guess_counter(0)
    if reset_caught:
        internal()
    elif guess!=value:
        print("You got it wrong :(")
        if assistance=="yes":
            if guess>value:
                print("The number is smaller than the guess.")
            else:
                print("The number is bigger than the guess.")
        guess=input("Enter your guess: ")
    else:
        print("Yay! You got it right!\n" \
              f'Great job {name}!\n' \
                f'You took {guess_count} guesses to get it right!')
        guess_counter(1)
        if plays>=1:
                print("Least amount of guesses you took",min(guess_arr))
        play=input("Do you wanna play again? ")
        if corrector(play, "yes", "no")=="yes":
            internal()
        else:
            print("Thanks for playing!!\n" \
                  "See you soon!")
            break