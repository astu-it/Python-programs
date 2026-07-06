import random


tried = 0
random_number = random.randint(1, 100)

while True:
    user_number = int(input("Makea Guess of the Number: "))
    
    if user_number <= 0:
        print("please type a number greater than zero")
        tried+=1

    elif user_number < random_number:
        print("Enter the higher number")
        tried+=1

    elif user_number > random_number:
        print("Enter the lower number")
        tried+=1

    else:
        print("Congrats! You guessed it correct")
        print(f"Tries: {tried}")
        break
