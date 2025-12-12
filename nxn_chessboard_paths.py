from math import *


def find_num_paths(n):
    return comb((2*n-2),(n-1))


answer_list = []
cumulative_answer_list = []
target = int(input("Up to what number do you want to go?: "))
temp_num_paths = 0
temp_answer_dict = {}
temp_num_previous_paths = {}

for i in range(1, 1+target):
    temp_num_paths = find_num_paths(i)
    temp_answer_dict[str(i)] = str(temp_num_paths)
    answer_list.append(temp_answer_dict)

    while temp_num_paths != 0:
         

    temp_answer_dict = {}

for i in range(len(answer_list)):
    print(answer_list[i])

