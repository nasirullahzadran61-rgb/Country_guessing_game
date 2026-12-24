import json
import random
from pyscript import document, when, window



with open("countries.json", "r", encoding="utf-8") as file:
                questions = json.load(file)
                
score = 0
hearts = 3
points = 4
country = None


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
    
def render_leaderboard():
    raw = window.localStorage.getItem("leaderboard")
    board = json.loads(raw) if raw else []
    list_el = document.querySelector("#leaderboard-list")
    list_el.innerHTML = "".join(f"<li>{entry['name']} — {entry['score']} pts</li>" for entry in board)
    
def save_score(final_score):
    username = document.querySelector("#username-input").value.strip() or "Anonymous"
    raw = window.localStorage.getItem("leaderboard")
    board = json.loads(raw) if raw else []
    found = False
    
    for entry in board:
        if entry["name"].lower() == username.lower():
            found = True
            if final_score > entry["score"]:
                entry["score"] = final_score
                entry["name"] = username
                
    if not found:
        board.append({"name": username, "score": final_score})
    board.append({"name": username, "score": final_score})
    board.sort(key=lambda x: x["score"], reverse=True)
    board = board[:5]
    window.localStorage.setItem("leaderboard", json.dumps(board))
    render_leaderboard()
    
    
def use_hint(event):
    global points
    if hearts <= 0:
        return

    clues = get_next_clue(country)
    if clues:
        points -= 1
        document.querySelector("#clue-type").innerText = clues["type"]
        document.querySelector("#clue-hint").innerText = clues["hint"]
    else:
        document.querySelector("#feedback").innerText = "No more hints!"


    
    
@when("keydown", "#guess-input")
def handle_enter(event):
    if event.key == "Enter":
        submit_guess(event)


def submit_guess(event):
    global score, hearts
    if hearts <= 0:
        return

    input_box = document.querySelector("#guess-input")
    guess = input_box.value
    if not guess.strip():
        return
    input_box.value = ""

    if check_guess(guess, country):
        score += points
        document.querySelector("#score").innerText = f"Score: {score}"
        document.querySelector("#feedback").innerText = "Correct! You did smth good!"
        new_round()
    else:
        hearts -= 1
        document.querySelector("#hearts").innerText = "❤️ " * hearts
        document.querySelector("#feedback").innerText = f"Wrong! It was {country['name']}"
        if hearts <= 0:
            document.querySelector("#clue-type").innerText = "Game Over!"
            document.querySelector("#clue-hint").innerText = f"Final Score: {score}"
            save_score(score)
            document.querySelector("#restart-btn").style.display = "inline-block"
        else:
            new_round()
@when("click", "#restart-btn")            
def restart_game(event):
    global score, hearts, questions
    score = 0
    hearts = 3
    with open("countries.json", "r", encoding="utf-8") as file:
        questions = json.load(file)
    document.querySelector("#score").innerText = "Score: 0"
    document.querySelector("#hearts").innerText = "❤️ ❤️ ❤️"
    document.querySelector("#feedback").innerText = ""
    document.querySelector("#restart-btn").style.display = "none"
    new_round()

def new_round():
    global country, points
    points = 4
    country = random.choice(questions)
    questions.remove(country)
    clue = get_next_clue(country)
    document.querySelector("#clue-type").innerText = clue["type"]
    document.querySelector("#clue-hint").innerText = clue["hint"]

new_round()
render_leaderboard()
 

