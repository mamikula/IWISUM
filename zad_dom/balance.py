import math
import random
import numpy as np
import csv
import gym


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

        self.buckets = [5, 6, 12, 1]
        self.q_table = np.zeros(self.buckets + [self.environment.action_space.n])

    def learn(self, max_attempts, csv_writer):
        for attempt_no in range(max_attempts):
            reward_sum = self.attempt()
            csv_writer.writerow([self.attempt_no, reward_sum])

    def attempt(self):
        observation = self.discretise(self.environment.reset())
        done = False
        reward_sum = 0.0
        while not done:
            action = self.pick_action(observation)
            new_observation, reward, done, info = self.environment.step(action)
            new_observation = self.discretise(new_observation)
            self.update_knowledge(action, observation, new_observation, reward)
            observation = new_observation
            reward_sum += reward
        self.attempt_no += 1
        return reward_sum

    def discretise(self, observation):
        discretised_observation = []

        for i, obs in enumerate(observation):
            upper_bound = self.upper_bounds[i]
            lower_bound = self.lower_bounds[i]
            bucket_width = (upper_bound - lower_bound) / self.buckets[i]
            bucket_index = int((obs - lower_bound) / bucket_width)
            bucket_index = min(self.buckets[i] - 1, max(0, bucket_index))
            discretised_observation.append(bucket_index)

        return tuple(discretised_observation)

    def pick_best_action(self, observation):
        best_action = self.environment.action_space.sample()
        max_reward = self.q_table[observation][best_action]
        for action in range(self.environment.action_space.n):
            reward = self.q_table[observation][action]
            if reward > max_reward:
                max_reward = reward
                best_action = action
        return best_action

    def pick_action(self, observation):
        if random.uniform(0, 1) < self.epsilon:
            return self.environment.action_space.sample()
        return self.pick_best_action(observation)

    def update_knowledge(self, action, observation, new_observation, reward):
        best_future_q = np.max(self.q_table[new_observation])
        current_q = self.q_table[observation][action]
        self.q_table[observation][action] = current_q + self.alpha * (reward + self.gamma * best_future_q - current_q)

    def update_knowledge_sarsa(self, action, observation, new_observation, reward):
        self.q_table[observation][action] += self.alpha * (reward + self.gamma * self.q_table[new_observation][self.pick_action(new_observation)] - self.q_table[observation][action])

def main():
    parameters = (0.02, 0.02, 0.99)
    with open('results2.csv', mode='w', newline='') as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow(['Attempt No', 'Total Reward'])
        learner = QLearner(parameters[0], parameters[1], parameters[2], [5, 6, 12, 1])
        learner.learn(10000, csv_writer)


if __name__ == '__main__':
    main()
