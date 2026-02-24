# Jacob Brenner 700757758
# subtraction quiz
import random  # import random class
num1 = random.randint(0, 9)  # two random numbers between 0 and 9
num2 = random.randint(0, 9)

if num1 < num2:  # if the second number is larger than the first
    num1, num2 = num2, num1  # swap the numbers positions

answer = int(input("What is " + str(num1) + " - " + str(num2) + "? "))  # prompt user to enter an answer for the problem
ls1 = {answer}  # begins the set with the first answer entered by the user
while num1 - num2 != answer:  # while the right answer is not entered
    answer = int(input("Wrong answer. Try again. What is " + str(num1) + " - " + str(num2) + "? "))  # error prompt
    if answer in ls1:  # if the answer is found in the list
        print("You already entered", answer)  # error message
    else:
        ls1.add(answer)  # adds the new duplicate to the set
print("You got it")  # success message
