import random

def play(player1, player2, num_games, verbose=False):
    player1_wins = 0
    player2_wins = 0
    ties = 0

    prev_play1 = ""
    prev_play2 = ""

    for i in range(num_games):
        move1 = player1(prev_play2)
        move2 = player2(prev_play1)

        if move1 not in ["R", "P", "S"]:
            move1 = "R"
        if move2 not in ["R", "P", "S"]:
            move2 = "R"

        if move1 == move2:
            ties += 1
        elif (
            (move1 == "R" and move2 == "S")
            or (move1 == "P" and move2 == "R")
            or (move1 == "S" and move2 == "P")
        ):
            player1_wins += 1
        else:
            player2_wins += 1

        prev_play1 = move1
        prev_play2 = move2

        if verbose:
            print(f"Game {i+1}: Player1: {move1} | Player2: {move2}")

    return {
        "Player1": player1_wins,
        "Player2": player2_wins,
        "Ties": ties,
    }


def quincy(prev_play, opponent_history=[]):
    choices = ["R", "P", "S", "R", "P"]
    return choices[len(opponent_history) % len(choices)]


def abbey(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    guess = "R"
    if len(opponent_history) >= 3:
        guess = opponent_history[-3]
    return guess


def kris(prev_play, opponent_history=[]):
    if prev_play == "":
        return "R"
    if prev_play == "R":
        return "P"
    if prev_play == "P":
        return "S"
    if prev_play == "S":
        return "R"


def mrugesh(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    freq = {"R": 0, "P": 0, "S": 0}
    for move in opponent_history:
        freq[move] += 1

    prediction = max(freq, key=freq.get)
    if prediction == "R":
        return "P"
    if prediction == "P":
        return "S"
    return "R"
