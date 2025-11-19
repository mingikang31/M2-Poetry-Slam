"""
markov.py
Mingi Kang
A Markov Chain implementation for poem generation. MarkovChain is a class that models state transitions based on a given transition matrix and can generate sequences of states.
"""

import numpy as np
import random 

class MarkovChain:
    def __init__(self, states, transition_matrix, defaults=["sweet", "savory", "zesty"]):
        self.states = states 
        self.transition_matrix = transition_matrix
        self.state_index = {state: i for i, state in enumerate(states)}
        self.current_state = random.choice(states)
        self.defaults = defaults

    def get_next_state(self):
        """Get the next state based on the current state and transition probabilities."""
        current_index = self.state_index[self.current_state]
        probabilities = self.transition_matrix[current_index] 
        self.current_state = np.random.choice(self.states, p=probabilities)
        return self.current_state

    def generate_sequence(self, length):
        """Generate a sequence of states of the specified length."""
        sequence = [self.current_state] 
        for _ in range(length - 1):
            sequence.append(self.get_next_state())
        return sequence

    def get_random_default(self):
        """Get a random default state."""
        return random.choice(self.defaults)

    def generate_sequence_with_defaults(self, length):
        """Generate a sequence of states with default states inserted at random intervals."""
        sequence = [self.current_state] 
        for _ in range(length - 1):
            # Get next state from Markov chain for sequence
            next_state = self.get_next_state()
            sequence.append(next_state)

            # 75% chance to insert a default state
            if random.random() < 0.75: 
                sequence.append(self.get_random_default())
                
        return sequence