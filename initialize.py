"""
initialize.py 
Mingi Kang

Run this file to initialize and create necessary pickle files for the Poem Generation Project.
"""

from template import TemplateGenerator
from text_preprocessor import TextPreprocessor
from bag_of_words import BagOfWords

from utils import save_to_pickle, load_from_pickle
import os


def main():
    # Initialize Text Preprocessor 
    textpreprocessor = TextPreprocessor("Data/PoetryFoundationData.csv")
    save_to_pickle(textpreprocessor, "Pickle/preprocessor.pkl")
    print("TextPreprocessor pickle file created.")

    # Initialize Bag of Words
    bag_of_words = BagOfWords(textpreprocessor.all_words)
    save_to_pickle(bag_of_words, "Pickle/bag_of_words.pkl")
    print("BagOfWords pickle file created.")

    # Initialize template generator 
    sentences = [] 
    for i in range(len(textpreprocessor.poems)):
        sentences.extend(textpreprocessor.poems[i]["sentences"])

    template_generator = TemplateGenerator(
        sentences=sentences,
        all_words=set(textpreprocessor.all_words)
    )
    save_to_pickle(template_generator, "Pickle/template_generator.pkl")
    print("TemplateGenerator pickle file created.")


if __name__ == "__main__":
    main()