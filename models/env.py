# import numpy as np
# import random

# class MedicalEnv:
#     def __init__(self, X, y):
#         self.X = X.values
#         self.y = y
    
#     def reset(self):
#         idx = random.randint(0, len(self.X)-1)
#         self.case = self.X[idx]
#         self.label = self.y[idx]
        
#         self.state = np.zeros(len(self.case))
#         self.asked = set()
        
#         return self.state
    
#     def step(self, action):
#         self.asked.add(action)
#         self.state[action] = self.case[action]
        
#         reward = -1
#         done = False
        
#         if len(self.asked) >= 5:
#             pred = self.predict()
#             reward += 100 if pred == self.label else -50
#             done = True
        
#         return self.state, reward, done
    
#     def predict(self):
#         dist = ((self.X - self.state)**2).sum(axis=1)
#         return self.y[np.argmin(dist)]
    





import numpy as np

class MedicalEnv:
    def __init__(self, X):
        self.X = X
        self.state = np.zeros(X.shape[1])

    def reset(self):
        self.state = np.zeros(self.X.shape[1])
        return self.state

    def step(self, action):
        self.state[action] = 1
        reward = 1
        done = False
        return self.state, reward, done