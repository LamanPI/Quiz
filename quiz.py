import random
import re
import sys

class QuizGame():

    def __init__(self, ques, choi, answ):
        self.users = {}
        self.questions = []
        self.choices = []
        self.answers = []

        try:
            with open(ques, "r", encoding="utf-8") as file:
                for line in file:
                    if line.strip(): self.questions.append(line.strip())
            
            with open(choi, "r", encoding="utf-8") as file:
                for line in file:
                    if line.strip(): self.choices.append(line.strip())
                    
            with open(answ, "r", encoding="utf-8") as file:
                for line in file:
                    if line.strip(): self.answers.append(line.strip().upper())
            
        except:
            print("Could not find the file, please make sure the name is correct")
            sys.exit()


    def user_acc(self):
        while True:
            acc = input("Do you have an acc? --> Yes/No \n ")
            if acc.strip().lower() == "yes":
                return self.login()
            elif acc.strip().lower() == "no":
                return self.register()
            else:
                print("You can only answer yes or no \n ")
                continue


    def login(self):
        name = input("Please enter the name of your acc \n").strip()
        if name in self.users:
            password = input("Please enter the password \n ").strip()
            if " " in password:
                print("Invalid password: Passwords cannot contain spaces! \n")
                return False
            if password == self.users[name]:
                print("You've successfully entered to your acc \n ")
                return True
            else:
                print("Invalid password \n ")
                return False
        else:
            print("Account doesn't exist \n")
            return False


    def right(self, password):
            pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[@!$])\S{6,}$"
            if re.match(pattern, password):
                return True
            return False
    

    def register(self):
        while True:
            name = input("Please enter the name of your acc: \n ")

            if name in self.users:
                print("That name is already taken \n ")
                ask = input("Do you want to log in into your acc? \n ")
                if ask.strip().lower() == "yes":
                    return self.login()
                elif ask.strip().lower() == "no":
                    continue
                else:
                    print("Invalid input, you csn only choose yes or no \n ")
                    continue
            else:
                while True:
                    password = input("Create a password. Paswword must contain at least 6 characters long, at least one uppercase & one lowercase letter, At least one special symbol (@, !, $)\n ")
                    if " " in password:
                        print("Invalid input: Passwords absolutely cannot contain spaces! \n")
                        continue
                    if self.right(password):
                        self.users[name] = password
                        print("You've successfully registered \n ")
                        return True
                    else:
                        print("Invalid input")
                        continue


    def start_quiz(self):
        score = 0
        mis = 0
        mistakes = []
        print("---QUIZ HAS STARTED---")
        avaible_index = list(range(len(self.questions)))
        random_index = []


        for i in range(5):
            chosen_index = random.choice(avaible_index)
            random_index.append(chosen_index)
            avaible_index.remove(chosen_index)

        for index in random_index:
            print(self.questions[index])
            print(self.choices[index])
            
            while True:
                user_answer = input("input your answer --> A/B/C/D \n").strip().upper()

                if user_answer in ["A", "B", "C", "D"]:
                    break
                else:
                    print("Invalid input: Please enter a correct variant (A, B, C, or D)!")

            if user_answer == self.answers[index]:
                score += 1
            else:
                mistakes.append(f"Question: {self.questions[index]} Your answer: {user_answer}, Correct answer: {self.answers[index]}")
                mis += 1
        print("---QUIZ ENDED---")
        print(f"Your score: {score}")
        print(f"Your mistakes: {mis}--> {mistakes}")

game = QuizGame("questions.txt", "choices.txt", "answers.txt")
while True:
    if game.user_acc():
        game.start_quiz()
    else:
        print("Invalid log in, try again")