"""
utils.py 
Mingi Kang

Utility functions for Poem Generation Project. This includes functions for saving and loading objects using pickle, ....., add more later
"""

import pickle 


def save_to_pickle(obj, filename):
    """Saves an object to a pickle file."""
    with open(filename, 'wb') as f:
        pickle.dump(obj, f)

def load_from_pickle(filename):
    """Loads an object from a pickle file."""
    with open(filename, 'rb') as f:
        return pickle.load(f)