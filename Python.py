import json
import random
score = 0
hearts = 3
with open("countries.json", "r", encoding="utf-8") as file:
                questions = json.load(file)
                


    
    
    
def check_guess(guess, country):
    clean = guess.strip().lower()
    if clean == country["name"].lower() or clean in country["aliases"]:
        return True
    else:
        return False
    
    
def get_next_clue(country):
    if country["clues"]:
        clue = random.choice(country["clues"])
        country["clues"].remove(clue)
        return clue
    else:
        return None
            
while questions and hearts > 0:
    points = 4
    print("❤️ " * hearts)
    country = random.choice(questions)
    questions.remove(country)

    clue = get_next_clue(country)
    print(clue["type"])
    print(clue["hint"])

    while True:
        answer = input("Give me your answer: ")
        clean_answer = answer.strip().lower()

        if clean_answer == "hint":
            clue = get_next_clue(country)
            if clue:
                points -= 1
                print(clue["type"])
                print(clue["hint"])
            else:
                print("no clues left i guess")
            continue

        if clean_answer == "quit":
            print("Game over! final score: ", score, "hearts: ", hearts)
            exit()

        if check_guess(answer, country):
            print("correct!")
            score += points
            print("score: ", score)
            break
        else:
            print("well i mean... your wrong..", country["name"])
            hearts -= 1
            break

print("Game over! Final score:", score, "hearts: ", hearts)
