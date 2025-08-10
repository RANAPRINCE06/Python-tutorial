import random
# while True:
#      input("Press Enter to toss the win")
#      coin=random.choice(["Heads","Tails"])
#      print("You got",coin)

while True:
    start=input("Type 'start' to toss the coin or 'exit' to quit.\n").lower()
    
    if start=="start":
        coin=random.choice(["Heads","Tails"])
        print("You got:", coin)
        
    elif start=="exit":
        print("Exiting the coin toss game. Goodbye!!")
        break
    else:
        print("Invalid input, please type 'start' or 'exit'")