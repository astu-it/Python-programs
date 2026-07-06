from operator import contains


user_name=input("Type Your name:")
print("Welcome" , user_name.capitalize(), "to this adventure")

answer=input("You are on a dirt road, it has came to an end  and you can go left or right, which way way you wanna go? ").lower()

if answer=="left":
    answer=input("You come to a river, if you can walk around it or swim across? ").lower()
    if answer=="swim across":
        print("You got killed By Crocodile! You lose!")
    elif answer=="walk around":
        answer=input("Do you want to continue walking or sit on the bench? ").lower()
        if answer=="sit on the bench":
            answer=input("The bench had cow dung on it. You dirtied yourself! Do you want to wash in the river? ").lower()
            if answer=="yes":
                print("You lose! Crocodile killed you")
            elif answer=="no":
                print("YOU WON! You reached the  city bbut you clothes are dirty")
            else:
                print("You entered an invalid answer! You lose")
        elif answer=="continue walking":
            an=input("You got tired! Do you want to freshen up from the river? ").lower()
            if an=="yes":
                print("You lose! A monkey took your clothes")
            elif an=="no":
                print("You reached the city!! YOU WON")
            else:
                print("You entered an invalid value! You lose")
        else:
            print("Invalid answer! You lose")

elif answer=="right":
    choice=input("You Have bridge to cross How would you like to cross it ? Through boat or by walk ").lower()
    if "boat" in choice:
        print("You lose! Crocodile Killed you")
    elif "walk" in choice:
        print("YOU WON! City came")
    else:
        print("You lose! It was invalid answer:")    

else:
    print("It's not valid! You lose!")