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


    def generate(self, max_length=50, start_words=None):
        # Initialize starting key and n-gram model
        current_key, n, ngram = self.initialize_generation(start_words)
        results = []
        
        # Generate words until max length reached
        while len(results) < max_length:
            next_word = self.get_next_word(results, current_key, ngram, n)
            results.append(next_word)
            current_key = tuple(results[-n:])
        
        return start_words, ' '.join(results)

    def generate_with_pos_tags(self, pos_tags, start_words, template_generator):
        # Initialize starting key and n-gram model
        current_key, n, ngram = self.initialize_generation(start_words)
        results = []
        results_punct = [] 
        
        # Generate words matching the given POS tags
        for pos_tag in pos_tags[len(results):]:
            if pos_tag in string.punctuation:
                results_punct.append(pos_tag)
                continue
            
            next_word = self.get_next_word_pos_tag(pos_tag, results, current_key, ngram, n, template_generator)
            results_punct.append(next_word)
            results.append(next_word)
            
            current_key = tuple(results[-n:])
        
        return start_words, ' '.join(results_punct)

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
            # print("Checking key:", key, "in", f'ngrams_n{i}')
            if key in ngram:
                return key, i, ngram

        return None, None, None

    def initialize_generation(self, start_words):
        """Initialize generation by finding matching key or selecting random start"""

        start_words = word_tokenize(start_words.lower())

        start_words = [word for word in start_words if word not in string.punctuation]
        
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

        # print(current_key)
        if isinstance(current_key, list):
            current_key = tuple(current_key)
        
        if current_key in ngram:
            return random.choice(ngram[current_key])

        for i in range(n-1, 0, -1):
            key = tuple(results[-i:]) if i != 1 else (results[-1],)

            lower_ngram = getattr(self, f'ngrams_n{i}')
            if key in lower_ngram:
                return random.choice(lower_ngram[key])

        return random.choice(list(self.ngrams_n1.values()))
 
    def get_next_word_pos_tag(self, pos_tag, results, current_key, ngram, n, template_generator):
        """Get the next word based on current key and n-gram, matching the desired POS tag"""
        if isinstance(current_key, list):
            current_key = tuple(current_key)
    
        # Try to find word with matching POS tag in current n-gram
        if current_key in ngram:
            candidates = [word for word in ngram[current_key] if nltk.pos_tag([word])[0][1] == pos_tag]
            if candidates:
                return random.choice(candidates)
        
        # Backoff to lower order n-grams
        for i in range(n-1, 0, -1):
            # Check if results has enough elements
            if len(results) < i:
                continue
                
            key = tuple(results[-i:]) if i != 1 else (results[-1],)
            
            lower_ngram = getattr(self, f'ngrams_n{i}')
            if key in lower_ngram:
                candidates = [word for word in lower_ngram[key] if nltk.pos_tag([word])[0][1] == pos_tag]
                if candidates:
                    return random.choice(candidates)
        
        # If no matching POS tag found in n-grams, get from template generator's word_pos_tags
        if template_generator and pos_tag in template_generator.word_pos_tags:
            candidates = template_generator.word_pos_tags[pos_tag]
            if candidates:
                return random.choice(candidates)

        if self.ngrams_n1: 
            return random.choice(list(self.ngrams_n1.values()))[0]
        
        return "the"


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

    generated_text_pos = ngram_model.generate_with_pos_tags(['DT', 'NN', 'VBZ', 'IN', 'DT', 'NN'], start_words="the dog")
    print("Generated Text with POS tags: ", generated_text_pos)