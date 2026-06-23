import random

def game():
    print("You are playing a game")
    score = random.randint(1, 200)

    with open("hiscore.txt", "r") as f:
        highscore = f.read()

    if highscore == "":
        highscore = 0
    else:
        highscore = int(highscore)

    print(f"Your score is {score}")

    if score > highscore:
        with open("hiscore.txt", "w") as f:
            f.write(str(score))
        return score

    return highscore

game()