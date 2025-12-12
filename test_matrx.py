import numpy as np


a = np.array([[0,0,0,0],
              [1/3,0,2/3,0],
              [0,2/3,0,1/3],
              [0,0,1,0]])
for i in range(4):
    a = np.matmul(a,a)

print(a)