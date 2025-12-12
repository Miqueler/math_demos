import random as rnd


n = int(input("How many times do you want to run the cicle?: "))
shufled_list = (list(range(1,15)))
total = 0


for j in range(n):
    local_maxima = 0
    rnd.shuffle(shufled_list)
    for i in range(len(shufled_list)):
        if i == 0:
            if shufled_list[0] > shufled_list[1]: 
                local_maxima += 1
        elif i == len(shufled_list) - 1:
            if shufled_list[i] > shufled_list[i - 1]:
                local_maxima += 1
        else:
            if shufled_list[i] > shufled_list[i - 1] and shufled_list[i] > shufled_list[i + 1]:
                local_maxima += 1
    total += local_maxima

print(f"the avrg num of local maxima was: {total/n}")