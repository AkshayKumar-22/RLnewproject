import numpy as np
import random
Q = np.zeros((4,4))
alpha = 0.1
gamma = 0.9
epsilon = 0.2

def get_reward(state):
    if state == 3:
        return 1
    return 0
print(Q)