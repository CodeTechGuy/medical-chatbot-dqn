# import pandas as pd
# import torch
# import os

# from sklearn.preprocessing import LabelEncoder
# from models.env import MedicalEnv
# from models.agent import DQNAgent

# def train():
#     print("🚀 Training started...")

#     # Load data
#     df = pd.read_csv("data/Training.csv")
    
#     X = df.drop(columns=['prognosis'])
#     y = df['prognosis']
    
#     le = LabelEncoder()
#     y_enc = le.fit_transform(y)

#     # Initialize env + agent
#     env = MedicalEnv(X, y_enc)
#     agent = DQNAgent(X.shape[1], X.shape[1])  # ✅ agent defined here

#     episodes = 500

#     for ep in range(episodes):
#         state = env.reset()
#         asked = set()
#         done = False

#         while not done:
#             action = agent.select_action(state, asked)
#             asked.add(action)

#             next_state, reward, done = env.step(action)

#             agent.buffer.push(state, action, reward, next_state, done)

#             state = next_state

#         if ep % 50 == 0:
#             print(f"Episode {ep} completed")

#     # ✅ SAVE MODEL HERE (inside function, after training)
#     os.makedirs("saved_models", exist_ok=True)

#     torch.save(agent.model.state_dict(), "saved_models/dqn_model.pth")

#     print("✅ Model saved successfully!")

# # ✅ THIS LINE IS CRITICAL
# if __name__ == "__main__":
#     train()








from models.agent import Agent
from utils.preprocessing import load_data

X, _ = load_data()

agent = Agent(X.shape[1], X.shape[1])

print("Training placeholder (add RL loop if needed)")
