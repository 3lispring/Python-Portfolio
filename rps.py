#eli
#rock paper scissors
# rock = 1 paper = 3 scissors = 2


#init

import random
print("Welcome to Rock, Paper Or Scissors!")

def rps():

        Player_Wins = 0
        Computer_Wins = 0
        Draw = 0

        while True:
            user_input = input("Rock Paper or Scissors? Type Done When You Finish Playing!")

            move2 = random.randint (1,3)

            #player chooses rock
            if user_input == "Rock" and  move2 == 1:
                print("Tie Game!")
                Draw = Draw +1

            elif user_input == "Rock" and  move2 == 2:
                print("You Win!")
                print("Rock beats Scissors")
                Player_Wins = Player_Wins +1

            elif user_input == "Rock" and  move2 == 3:
                print("Computer Wins!")
                print("Paper beats Rock")
                Computer_Wins = Computer_Wins +1

            #player chooses paper
            elif user_input == "Paper" and move2 == 1:
                print("You Win!")
                print("Paper beats Rock!")
                Player_Wins = Player_Wins +1

            elif user_input == "Paper" and move2 == 2:
                print("Computer Wins!")
                print("Scissors beats Paper!")
                Computer_Wins = Computer_Wins +1

            elif user_input == "Paper" and move2 == 3:
                    print("Tie Game")
                    print("Go Again!")
                    Draw = Draw +1

            #player chooses scissors
            elif user_input == "Scissors" and move2 == 1:
                print("Computer Wins!")
                print("Rock beats Scissors!")
                Computer_Wins = Computer_Wins +1

            elif user_input == "Scissors" and move2 == 2:
                print("Tie Game!")
                print("Go Again!")
                Draw = Draw +1

            elif user_input == "Scissors" and move2 == 3:
                print("You Win!")
                print("Scissors beats Paper!")
                Player_Wins = Player_Wins +1

            else:
                break
            print(f"Player_Wins:{Player_Wins} Computer_Wins:{Computer_Wins} Draw:{Draw}")
            continue
rps()
