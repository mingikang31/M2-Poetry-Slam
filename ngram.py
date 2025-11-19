"""
ngram.py 
Mingi Kang

A n-gram implementation for poem generation. NGram is a class that builds n-grams from a given text and can generate new text based on the learned n-grams. Values of n can be specified during intialization. 
"""

import random 
import nltk 
from nltk.tokenize import word_tokenize, sent_tokenize
import string 



class NGram: 
    def __init__(self, lines: list[str]):
        
        self.lines = lines
        self.ngrams_n1 = self.create_ngrams(1, lines)
        self.ngrams_n2 = self.create_ngrams(2, lines)
        self.ngrams_n3 = self.create_ngrams(3, lines)
        self.ngrams_n4 = self.create_ngrams(4, lines)
        self.ngrams_n5 = self.create_ngrams(5, lines)
        

    def create_ngrams(self, n, lines: list[str]):
        ngrams = {}

        for line in lines: 
            tokens = word_tokenize(line)
            tokens = [token for token in tokens if token not in string.punctuation]
            tokens = [token.lower() for token in tokens if token]
            if not len(tokens) < n:
                for i in range(len(tokens) - n):
                    key = tuple(tokens[i:i+n])
                    next_word = tokens[i+n]
                    if key not in ngrams:
                        ngrams[key] = []
                    ngrams[key].append(next_word)
                    
        print(f"Created {len(ngrams)} {n}-grams.")
        return ngrams 
    
    # def generate(self, max_length=50, start_words=None):

    #     start_words = word_tokenize(start_words.lower()) if start_words else None
        
    #     if start_words: 
    #         current_key = None
    #         for i in range(1,5, -1):
    #             n_gram = getattr(self, f'ngrams_n{i}')


    #             key = tuple(start_words[-i:]) if i != 1 else (start_words[-1],)

    #             print(key)
    #             if key in getattr(self, f'ngrams_n{i}'):
    #                 current_key = key
    #                 n = i
    #                 ngram = getattr(self, f'ngrams_n{i}')
    #                 break

    #         if not current_key: 
    #             print("The provided start words are not in the trained model.")
    #             current_key = random.choice(list(self.ngrams_n3.keys()))
    #             n = 3
    #             ngram = self.ngrams_n3
    #     else:
    #         current_key = random.choice(list(self.ngrams_n3.keys()))
    #         n = 3
    #         ngram = self.ngrams_n3

    #     results = current_key.copy()
        

    #     while len(results) < max_length:
    #         if tuple(current_key) not in ngram:
    #             for i in range(1, 5, -1):
    #                 key = tuple(results[-i:]) if i != 1 else (results[-1],)
    #                 if key in getattr(self, f'ngrams_n{i}'):
    #                     next_word = random.choice(getattr(self, f'ngrams_n{i}')[key])
    #                     results.append(next_word)
    #                     current_key = tuple(results[-i:])
    #         next_word = random.choice(ngram[tuple(current_key)])
    #         results.append(next_word)
    #         current_key = tuple(results[-n:])
    #     return ' '.join(results)

    def generate(self, max_length=50, start_words=None):
        # Initialize starting key and n-gram model
        current_key, n, ngram = self.initialize_generation(start_words)
        results = list(current_key)
        
        # Generate words until max length reached
        while len(results) < max_length:
            next_word = self.get_next_word(results, current_key, ngram, n)
            results.append(next_word)
            current_key = tuple(results[-n:])
        
        return ' '.join(results)

    

    ### Helper functions for generating ###
    def get_random_start(self):
        """Get a random starting key from 3-grams"""
        current_key = random.choice(list(self.ngrams_n3.keys()))
        return current_key, 3, self.ngrams_n3

    def find_matching_key(self, start_words):
        """Find the highest order n-gram key matching the end of start_words"""

        for i in range(5, 0, -1):
            key = tuple(start_words[-i:]) if i != 1 else (start_words[-1],)
            ngram = getattr(self, f'ngrams_n{i}')

            if key in ngram:
                return key, i, ngram

        return None, None, None

    def initialize_generation(self, start_words):
        """Initialize generation by finding matching key or selecting random start"""

        start_words = word_tokenize(start_words.lower())
        
        if start_words:
            current_key, n, ngram = self.find_matching_key(start_words)

            if not current_key: 
                print("The provided start words are not in the trained model.")
                current_key, n, ngram = self.get_random_start()
        else:
            current_key, n, ngram = self.get_random_start()
        return current_key, n, ngram

    def get_next_word(self, results, current_key, ngram, n):
        """Get the next word based on current key and n-gram, with backoff to lower n-grams"""

        if tuple(current_key) in ngram:
            return random.choice(ngram[tuple(current_key)])

        for i in range(n-1, 0, -1):
            key = tuple(results[-i:]) if i != 1 else (results[-1],)

            lower_ngram = getattr(self, f'ngrams_n{i}')
            if key in lower_ngram:
                return random.choice(lower_ngram[key])

        return random.choice(list(self.ngrams_n1.values()))[0]            

if __name__ == "__main__":
    from utils import load_from_pickle, save_to_pickle
    from text_preprocessor import TextPreprocessor
    textpreprocessor = load_from_pickle("Pickle/preprocessor.pkl")

    ngram_model = NGram([sentence for poem in textpreprocessor.poems for sentence in poem["lines"]])
    save_to_pickle(ngram_model, "Pickle/ngram_model.pkl")
    print("NGram model pickle file created.")

    print(("dog",) in ngram_model.ngrams_n1)
    
    generated_text = ngram_model.generate(max_length=20, start_words="the dog is bathing in the sun today")
    print("Generated Text: ", generated_text)


    ngram_model = load_from_pickle("Pickle/ngram_model.pkl")
    generated_text = ngram_model.generate(max_length=20, start_words="love is in the air")
    print(generated_text)