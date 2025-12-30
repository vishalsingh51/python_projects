print("Welcome to the quiz game! ")

play = input("Do you want to play the game? ").lower()
if play != "yes":
    quit()
print("OK, Lets play the game!")

print("If made 1 correct you get 1 mark and for for 1 incorrect 0.25 mark deducted")

score = 0
ques = 0

answer = input("What CPU stands for? ").lower()
if answer == "central processing unit":
    print("Correct!")
    score += 1
    ques += 1
else:
    print("Incorrect!")
    score -= 0.25

answer = input("What GPU stands for? ").lower()
if answer == "graphics processing unit":
    print("Correct!")
    score += 1
    ques += 1
else:
    print("Incorrect!")
    score -= 0.25

answer = input("What RAM stands for? ").lower()
if answer == "random access memory":
    print("Correct!")
    score += 1
    ques += 1
else:
    print("Incorrect!")
    score -= 0.25

answer = input("What ROM stands for? ").lower()
if answer == "read only memory":
    print("Correct!")
    score += 1
    ques += 1
else:
    print("Incorrect!")
    score -= 0.25

print("You get " + str(ques) + " question correct!")
print("You get " + str(4 - ques) + " question incorrect!")
print("You get " + str(score) + " marks!")
print("You get " + str((ques/4)*100) + "%")



