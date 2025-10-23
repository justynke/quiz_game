print("Welcome. You get a bunch of questions. You get one point for every right answer.")
points = 0

answer = input("Do you want to play? (Y/N) \n")
if answer.lower() == "N":
    quit()


answer = input("What is the capital city of France?\n")
if answer.lower() == "paris":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is Paris")

answer = input("How many continents are there in the world?\n")
if answer.lower() == "7":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is 7")

answer = input("What color do you get when you mix blue and yellow?\n")
if answer.lower() == "green":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is green")

answer = input("Who painted the Mona Lisa?\n")
if answer.lower() == "leonardo da vinci":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is Leonardo da Vinci")

answer = input("What is the largest ocean on Earth?\n")
if answer.lower() == "the pacific ocean":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is The Pacific Ocean")

answer = input("How many days are there in a leap year?\n")
if answer.lower() == "366":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is 366")

answer = input("What is the tallest mountain in the world?\n")
if answer.lower() == "mount everest":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is Mount Everest")

answer = input("Which planet is known as the Red Planet?\n")
if answer.lower() == "mars":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is Mars")

answer = input("What is the fastest land animal?\n")
if answer.lower() == "cheetah":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is cheetah")

answer = input("How many legs does a spider have?\n")
if answer.lower() == "8":
    points +=1
    print("Correct!")
else:
    print("Wrong! The correct answer is 8")

print("Congratulations! You got ", points, "points!")