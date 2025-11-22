"""
interactive_poet.py
Mingi Kang

An InteractivePoet class that integrates various components such as BagOfWords, NGram model, TemplateGenerator, and TextPreprocessor to generate poem continuations with semantic coherence. It uses pre-trained word vectors to enhance the relevance of generated lines based on the context provided by the user.
"""
from bag_of_words import BagOfWords
from ngram import NGram
from template import TemplateGenerator
from text_preprocessor import TextPreprocessor
from utils import load_from_pickle, save_to_pickle
from nltk import word_tokenize, pos_tag
import random 
import gensim.downloader as api 
import numpy as np 


class InteractivePoet: 
    def __init__(self):
        # Load components from pickle files
        try:
            self.preprocessor = load_from_pickle("Pickle/preprocessor.pkl")
            self.bow = load_from_pickle("Pickle/bag_of_words.pkl")
            self.ngram_model = load_from_pickle("Pickle/ngram_model.pkl")
            self.template_generator = load_from_pickle("Pickle/template_generator.pkl")
        except FileNotFoundError as e:
            print(f"Error loading pickle files: {e}")
            print("Please run initialize.py first.")
            raise e

        self.poem_history = [] 
        self.context_window = 8

        # Semantic Word Vectors from Gensim
        self.word_vectors = api.load("glove-wiki-gigaword-100")

    def get_semantic_context(self, user_input):
        """Get a list of words from the most recent lines in the poem history for semantic context."""
        user_input = user_input.strip()
        user_input = word_tokenize(user_input)

        recent_line_vectors = [word for word in user_input if word in self.word_vectors]
        
        return ' '.join(recent_line_vectors)

    def semantic_coherence_score(self, candidate_sentence, context_words):
        """Calculate a semantic coherence score between the candidate sentence and context words."""
        candidate_words_vector  = [word for word in word_tokenize(candidate_sentence) if word in self.word_vectors]

        context_words = word_tokenize(context_words)
        context_words = [word for word in context_words if word in self.word_vectors]
        
        # calculate similarities 
        similarities = [] 
        for word in candidate_words_vector:
            for context_word in context_words:
                sim = self.word_vectors.similarity(word, context_word)
                similarities.append(sim)
                        
        return np.mean(similarities) if similarities else 0.0

    def generate_continuations_with_coherence(self, user_input, num_options=3):
        context = self.get_semantic_context(user_input)
        
        # Generate more candidates than needed
        candidate_continuations = []
        for i in range(7):
            ngram_option = self.ngram_continuation(user_input)[1]
            template_option = self.template_continuation(user_input)[1]
            hybrid_option = self.template_ngram_continuation(user_input)[1]
            candidate_continuations.extend([ngram_option, template_option, hybrid_option])

        # Remove duplicates and empty candidates
        candidate_continuations = list(set([c for c in candidate_continuations if c and c.strip()]))

        # Score candidates based on semantic coherence
        scored = [(candidate, self.semantic_coherence_score(candidate, context)) for candidate in candidate_continuations]
        scores = [s for c, s in scored]

        scored.sort(key=lambda x: x[1], reverse=True)
        
        # Filter candidates for basic coherence
        filtered_candidates = []
        for candidate, score in scored:
             if self.check_coherent(candidate, user_input):
                 filtered_candidates.append(candidate)
        
        # Fallback if filtering removes everything
        if not filtered_candidates:
             filtered_candidates = [c for c, s in scored]

        top_candidates = filtered_candidates[:5]
        return top_candidates

    def check_coherent(self, text, user_input=None):
        """Check for basic coherence properties."""
        words = text.lower().split()
        if len(words) < 3: return False # Too short
        
        # Check for back to back repetition
        for i in range(len(words) - 1):
            if words[i] == words[i+1]:
                return False

        # Check for overall repetition
        if len(set(words)) < len(words) * 0.7: 
            return False

        # Check against user input end to avoid repeating the last word
        if user_input:
            input_words = user_input.lower().split()
            if input_words and words:
                if words[0] == input_words[-1]:
                    return False

        return True

    def generate_continuation_options(self, user_input, num_options=3):
        """Generate multiple continuation options based on user input."""

        context = user_input.strip()
        options = [] 

        for i in range(num_options):
            if i == 0: 
                # Option 1: NGram continuation
                start, option = self.ngram_continuation(context)
            elif i == 1:
                # Option 2: Template-based continuation
                start, option = self.template_continuation(context)
            else:
                # Option 3: Template + NGram hybrid continuation
                start, option = self.template_ngram_continuation(context)
            options.append(option)
        return options

    def ngram_continuation(self, context):
        """Generate continuation using NGram model."""
        context_words = word_tokenize(context)
        relevant_context = ' '.join(context_words[-6:])

        start, continuation = self.ngram_model.generate(
            max_length=15, 
            start_words=relevant_context
        )
        return start, continuation

    def template_continuation(self, context):
        """Generate continuation using TemplateGenerator."""
        template = self.get_template(context)

        words = word_tokenize(context)
        pos_tags = pos_tag(words)

        generated_sentence = self.template_generator.fill_template(template, context)
        return context, generated_sentence

    def template_ngram_continuation(self, context):
        """Generate continuation using Template + NGram hybrid."""
        template = self.get_template(context)

        start, generated_sequence = self.ngram_model.generate_with_pos_tags(
            pos_tags=template,
            start_words=context, 
            template_generator=self.template_generator
        )
        return context, generated_sequence

    def get_template(self, context):
        template = self.template_generator.find_closest_template(context)

        n = random.randint(7, 15)
        if not template:
            template = self.template_generator.get_random_template(n)

        # Adjusted randomness for better coherence
        if random.random() < 0.25:
            template = self.template_generator.get_random_template(n)
        return template

