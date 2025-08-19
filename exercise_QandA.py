# crate a program that ask question from user and at last show points and show how much user win
# questions
questions = ["who is the founder of pakistan \nA) Quaid-e-azam B) Allama Iqbal C) Gandi D) Modi", "who is national poet of palistan \nA) Quaid-e-azam B) Allama Iqbal C) Gandi D) Modi", "who is the founder of india \nA) Quaid-e-azam B) Allama Iqbal C) Gandi D) Modi", "who is the current prime minister of pakistan \nA) Quaid-e-azam B) Allama Iqbal C) shahbaz sharif D) Modi", "who is the current prime minister of india \nA) Quaid-e-azam B) Allama Iqbal C) shahbaz sharif D) Modi","how many bowls in one over \nA) 0 B) 3 C) 5 D) 6", "how many continent in earth \nA) 1 B) 3 C) 7 D) 9", "who is shahid khan afridi \nA) cricketor B) actor C) racer D) footboller", "how many province in pakistan \nA) 5 B) 4 C) 2 D) 0","how many overs in ODI cricket \nA) 20 B) 40 C) 50 D) 30"]
# answers key
answers = ["A", "B", "C", "C", "D", "D", "C", "A", "A", "C"]

print("WELLCOME TO MUQABLA GAME")
name = input("enter you name")
print("Hello MR",name,"are you ready for play game and earn")
print("Y for yes")
initial_choice = input()

if initial_choice == "Y":
    question_quantity= 10
    points = 0
    for i in range(len(questions)):
        print(questions[i])
        ans = input(print("choose the correct answer A, B, C, D"))
        if ans==answers[i]:
            points = points + 10
        else:
            points = points - 5
        if i<(len(questions)-1):    
            print("enter N to next question and S to skip game from here")
            choice = input()
        else:
            print("your total score is ",points," points")
        if choice == "N":
            continue
        else:
            print("your total score is ",points," points")
            break
else:
    print("choose correct answer")