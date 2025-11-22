"""
ngram.py 
Mingi Kang

A n-gram implementation for poem generation. NGram is a class that builds n-grams from a given text and can generate new text based on the learned n-grams. Included NGram include N = 1 to 5 grams by default. Functions include text generation without constraints and with POS tag template guidance.
"""
import random 
import nltk 
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk import pos_tag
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
        """Create n-grams from list of text lines"""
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
        """Generate text based on n-grams starting from start_words"""
        # Initialize starting key and n-gram model
        current_key, n, ngram = self.initialize_generation(start_words)
        results = []
        
        full_context = list(current_key)

        # Generate words until max length reached
        while len(results) < max_length:
            # Get next word using full context
            next_word = self.get_next_word(full_context, current_key, ngram)

            # Check for back to back repetition
            if results and next_word == results[-1]:
                for i in range(5):
                    candidate = self.get_next_word(full_context, current_key, ngram)
                    if candidate != results[-1]:
                        next_word = candidate
                        break

            results.append(next_word)
            full_context.append(next_word)

            # Ensure key does not exceed max n-gram size
            key_len = min(len(full_context), 5)
            current_key = tuple(full_context[-key_len:])
            
            if len(results) > 7 and next_word in ['.', '!', '?']:
                break
        
        return start_words, ' '.join(results)

    def generate_with_pos_tags(self, pos_tags, start_words, template_generator):
        """Generate text matching the given POS tags starting from start_words"""
        # Initialize starting key and n-gram model
        current_key, n, ngram = self.initialize_generation(start_words)
        results = []
        results_punct = [] 
        full_context = list(current_key)
        
        # Generate words matching the given POS tags
        for pos_tag in pos_tags[len(results):]:
            if pos_tag in string.punctuation:
                results_punct.append(pos_tag)
                continue
            
            next_word = self.get_next_word_pos_tag(pos_tag, full_context, current_key, ngram, template_generator)
            results_punct.append(next_word)
            results.append(next_word)
            full_context.append(next_word)
            
            key_len = min(len(full_context), 5)
            current_key = tuple(full_context[-key_len:])
        
        return start_words, ' '.join(results_punct)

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
        if not start_words:
             return self.get_random_start()

        # Clean and tokenize start words
        start_words = word_tokenize(start_words.lower())
        start_words = [word for word in start_words if word not in string.punctuation]
        
        if start_words:
            current_key, n, ngram = self.find_matching_key(start_words)
            if not current_key: 
                current_key, n, ngram = self.get_random_start()
        else:
            current_key, n, ngram = self.get_random_start()
        return current_key, n, ngram

    def get_next_word(self, results, current_key, ngram):
        """Get the next word based on current key and n-gram, with backoff to lower n-grams"""
        if isinstance(current_key, list):
            current_key = tuple(current_key)
        
        if current_key in ngram:
            return random.choice(ngram[current_key])

        for i in range(5, 0, -1):
            key = tuple(results[-i:]) if i != 1 else (results[-1],)

            lower_ngram = getattr(self, f'ngrams_n{i}')
            if key in lower_ngram:
                return random.choice(lower_ngram[key])

        return random.choice(list(self.ngrams_n1.values()))[0] 
 
    def get_next_word_pos_tag(self, pos_tag, results, current_key, ngram, template_generator):
        """Get the next word based on current key and n-gram, matching the desired POS tag"""
        if isinstance(current_key, list):
            current_key = tuple(current_key)
    
        # Try to find word with matching POS tag in current n-gram
        if current_key in ngram:
            candidates = [word for word in ngram[current_key] if nltk.pos_tag([word])[0][1] == pos_tag]
            if candidates:
                return random.choice(candidates)
        
        # Backoff to lower order n-grams
        for i in range(5, 0, -1):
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

        # Last fallback to random word from unigram
        return random.choice(list(self.ngrams_n1.values()))[0]
        

