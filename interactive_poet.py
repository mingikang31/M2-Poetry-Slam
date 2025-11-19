from bag_of_words import BagOfWords
from ngram import NGram
from template import TemplateGenerator
from text_preprocessor import TextPreprocessor
from utils import load_from_pickle, save_to_pickle

import nltk 
from nltk import word_tokenize

import random 



class InteractivePoet: 
    def __init__(self):
        self.preprocessor = load_from_pickle("Pickle/preprocessor.pkl")
        self.bow = load_from_pickle("Pickle/bag_of_words.pkl")
        self.ngram_model = load_from_pickle("Pickle/ngram_model.pkl")
        self.template_generator = load_from_pickle("Pickle/template_generator.pkl")

        self.poem_history = [] 
        self.context_window = 6

    def generate_continuation_options(self, user_input, num_options=3):
        """Generate multiple continuation options based on user input."""

        context = user_input.strip()
        options = [] 

        for i in range(num_options):
            if i == 0: 
                option = self.ngram_continuation(context)
            elif i == 1:
                option = self.template_continuation(context)
            else:
                option = self.thematic_continuation(context)

            options.append(option)
        return options

    def ngram_continuation(self, context):
        """Generate continuation using NGram model."""
        continuation = self.ngram_model.generate(
            max_length=15,
            start_words=context
        )
        return continuation

    def template_continuation(self, context):
        """Generate continuation using TemplateGenerator."""
        template = self.template_generator.find_closest_template(context)
        if not template:
            template = self.template_generator.get_random_template(n=8)

        words = word_tokenize(context)
        pos_tags = nltk.pos_tag(words)
        context_words = [word for word, tag in pos_tags]

        generated_sentence = self.template_generator.fill_template(template, context_words)
        return generated_sentence

    
if __name__ == "__main__":
    poet = InteractivePoet()
    print("InteractivePoet initialized.")
    a = poet.ngram_model.generate(max_length=15, start_words="the sun")
    print(a)