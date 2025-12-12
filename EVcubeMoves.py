from random import randint
import matplotlib.pyplot as plt

counter = 0
moves_list = []

while counter < 1000000:
    state = 1
    moves = 0
    
    while state != 0:
        if state == 1:
            if randint(1,3) == 1:
                state = 0
            else:
                state = 2
        elif state == 2:
            if randint(1,3) == 1:
                state = 3
            else:
                state = 1
        else:
            state = 2
        moves += 1

    moves_list.append(moves)
    counter += 1

# plot distribution (histogram)
plt.hist(moves_list, bins=range(min(moves_list), max(moves_list)+2), density=True, edgecolor='black')
plt.xlabel("Number of Moves")
plt.ylabel("Probability Density")
plt.title("Distribution of Moves per Run")
plt.show()
