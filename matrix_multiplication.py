import numpy as np


a = np.array([[0,0,0,0],
              [1/3,0,2/3,0],
              [0,2/3,0,1/3],
              [0,0,1,0]])

ev = 0

n = 1
ev += (n+1) * a[1,0]
x = np.matmul(a, a)
n +=1
ev += n * x[1,0]
while True:
    x = np.matmul(x, a)
    n +=1
    ev += (n+1) * x[1,0]
    print(ev)