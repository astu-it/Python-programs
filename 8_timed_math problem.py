import random
import time

operators=["+","-","/","*"]
min_operands=0
max_operands=15
total_problems= 10

def generate_problem():
    left=random.randint(min_operands, max_operands)
    right=random.randint(min_operands, max_operands)
    operator=random.choice(operators)

    expr= str(left) + " " + operator+ " "+ str(right) 
    answer= round(eval(expr), 2)
    return expr, answer

wrong=0
attempts=0
input("Press enter to start")
print("---------------")
start_time=time.time()

for i in range(total_problems):
    expr, answer= generate_problem()
    while True:
        guess= input(f"Problem # {str(i+1)} : {expr} = ")
        if guess==str(answer):
            break
        wrong+=1
        attempts+=1
        if attempts==3:
            print(
                "correct answer of the question is", answer )
            break
        print("It was wrong")
        

end_time=time.time()
total_time=round(end_time - start_time, 2)


print("---------------")
print(f"Nice Work,  You finished in: {total_time}  seconds by {wrong} answers, and it took {attempts} attempts")
