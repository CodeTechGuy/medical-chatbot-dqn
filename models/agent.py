# import torch
# import random
# import numpy as np
# from collections import deque
# from .dqn import DQN

# class ReplayBuffer:
#     def __init__(self, size=10000):
#         self.buffer = deque(maxlen=size)
    
#     def push(self, *args):
#         self.buffer.append(args)
    
#     def sample(self, batch_size):
#         batch = random.sample(self.buffer, batch_size)
#         return zip(*batch)

# class DQNAgent:
#     def __init__(self, state_dim, action_dim):
#         self.model = DQN(state_dim, action_dim)
#         self.target = DQN(state_dim, action_dim)
        
#         self.optimizer = torch.optim.Adam(self.model.parameters(), lr=0.001)
#         self.buffer = ReplayBuffer()
        
#         self.gamma = 0.9
#         self.epsilon = 1.0
    
#     def select_action(self, state, asked):
#         if random.random() < self.epsilon:
#             return random.choice([i for i in range(len(state)) if i not in asked])
        
#         q = self.model(torch.FloatTensor(state))
#         for a in asked:
#             q[a] = -1e9
        
#         return torch.argmax(q).item()
    






import torch
import random
from .dqn import DQN

class Agent:
    def __init__(self, state_size, action_size):
        self.model = DQN(state_size, action_size)

    def act(self, state):
        state = torch.FloatTensor(state)
        q_values = self.model(state)
        return torch.argmax(q_values).item()