# The Minion Game (https://www.hackerrank.com/challenges/the-minion-game/problem)

def minion_game(string):
    vowels = "AEIOU"
    n = len(string)
    kevin_score = 0
    stuart_score = 0

    for i, ch in enumerate(string):
        points = n - i
        if ch in vowels:
            kevin_score += points
        else:
            stuart_score += points

    if kevin_score > stuart_score:
        print(f"Kevin {kevin_score}")
    elif stuart_score > kevin_score:
        print(f"Stuart {stuart_score}")
    else:
        print("Draw")
