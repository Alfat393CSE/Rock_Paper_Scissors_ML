import random

def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    # Default to "R" if we don't have enough history
    guess = "R"

    # Only start predicting after we have some history
    if len(opponent_history) > 3:
        # Look at the last 3 opponent moves
        last3 = "".join(opponent_history[-3:])

        # Build a dictionary of sequences
        sequences = {}
        for i in range(len(opponent_history) - 3):
            seq = "".join(opponent_history[i:i+3])
            next_move = opponent_history[i+3]
            if seq not in sequences:
                sequences[seq] = {"R":0, "P":0, "S":0}
            sequences[seq][next_move] += 1

        # If we’ve seen this sequence, predict the opponent’s next move
        if last3 in sequences:
            prediction = max(sequences[last3], key=sequences[last3].get)
        else:
            prediction = random.choice(["R","P","S"])

        # Play the move that beats the prediction
        beats = {"R":"P", "P":"S", "S":"R"}
        guess = beats[prediction]

    return guess
