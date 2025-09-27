import math
import random
import numpy as np
import csv
import gym
import pandas as pd
import matplotlib.pyplot as plt
#https://github.com/miksik98/iwisum/blob/main/2_RL/cart-pole.py



class QLearner:
    def __init__(self, epsilon, alpha, gamma, buckets):
        self.environment = gym.make('CartPole-v1')
        self.attempt_no = 1
        self.upper_bounds = [
            self.environment.observation_space.high[0],
            0.5,
            self.environment.observation_space.high[2],
            math.radians(50)
        ]
        self.lower_bounds = [
            self.environment.observation_space.low[0],
            -0.5,
            self.environment.observation_space.low[2],
            -math.radians(50)
        ]

        self.epsilon = epsilon
        self.alpha = alpha
        self.gamma = gamma
        self.buckets = buckets
        self.q_values = np.zeros(self.buckets + [self.environment.action_space.n])


    def learn(self, max_attempts, csv_writer):
        for _ in range(max_attempts):
            reward_sum = self.attempt()
            csv_writer.writerow([self.attempt_no, reward_sum])


    def attempt(self):
        observation = self.discretise(self.environment.reset())
        done = False
        reward_sum = 0.0
        while not done:
            # self.environment.render()
            action = self.pick_action(observation)
            new_observation, reward, done, info = self.environment.step(action)
            new_observation = self.discretise(new_observation)
            self.update_knowledge_sarsa(action, observation, new_observation, reward)
            observation = new_observation
            reward_sum += reward
        self.attempt_no += 1
        return reward_sum

    def discretise(self, observation):
        discretized_observation = []

        for idx, obs in enumerate(observation):
            bucket_width = (self.upper_bounds[idx] - self.lower_bounds[idx]) / self.buckets[idx]
            bucket_index = int((obs - self.lower_bounds[idx]) / bucket_width)
            bucket_index = min(self.buckets[idx] - 1, max(0, bucket_index))
            discretized_observation.append(bucket_index)

        return tuple(discretized_observation)


    def pick_action(self, observation):
        if random.uniform(0, 1) < self.epsilon:
            return self.environment.action_space.sample()

        best_action = self.environment.action_space.sample()
        max_reward = self.q_values[observation][best_action]
        for action in range(self.environment.action_space.n):
            reward = self.q_values[observation][action]
            if reward > max_reward:
                max_reward = reward
                best_action = action
        return best_action


    def update_knowledge(self, action, observation, new_observation, reward):
        self.q_values[observation][action] = \
            self.q_values[observation][action] * (1 - self.alpha) \
            + self.alpha * (reward + self.gamma * self.q_values[new_observation][action])


    def update_knowledge_sarsa(self, action, observation, new_observation, reward):
        self.q_values[observation][action] = \
            self.q_values[observation][action] \
            + self.alpha * (reward + self.gamma * self.q_values[new_observation][action] -
                            self.q_values[observation][action])




def main():
    parameters = (0.02, 0.02, 0.95)
    with open('results2.csv', mode='w', newline='') as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow(['Attempt No', 'Total Reward'])
        learner = QLearner(parameters[0], parameters[1], parameters[2], [1, 6, 12, 9])
        learner.learn(10000, csv_writer)
    # Wczytaj plik CSV
    data = pd.read_csv('results2.csv')

    # Stwórz wykres
    plt.figure(figsize=(10,6))
    plt.plot(data['Attempt No'], data['Total Reward'], linestyle='-', color='b')

    # Dodaj tytuł i opisy osi
    plt.title('Attempt No vs Total Reward')
    plt.xlabel('Attempt No')
    plt.ylabel('Total Reward')

    # Pokaż wykres
    plt.grid(True)
    plt.show()



if __name__ == '__main__':
    main()
