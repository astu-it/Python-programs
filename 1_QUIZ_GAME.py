print("Welcome to the Computer Quiz Game!!")

playing=input("Do you want to play? ")

if playing.upper() != "YES":
    quit()

score=0
print("Okay ! Let's play")
answer=input("What does CPU stand for? ").lower()
if answer=="central processing unit":
    print("correct!")
    score+=1
else:
    print("It's Wrong!")

answer=input("What does GPU stand for? ").lower()
if answer=="graphic processing unit":
    print("correct!")
    score+=1
else:
    print("It's Wrong!")

answer=input("What does RAM stand for? ").lower()
if answer=="Random Access Memory":
    print("correct!")
    score+=1
else:
    print("It's Wrong!")

answer=input("What does WWW stand for? ").lower()
if answer=="World wide web":
    print("correct!")
    score+=1
else:
    print("It's Wrong!")

answer=input("What does ALU stand for? ").lower()
if answer=="Arithmetic Logic unit":
    print("correct!")
    score+=1
else:
    print("It's Wrong!")

print("its the end of game!")
print(f"your Total Score is: {score} out of 5")
