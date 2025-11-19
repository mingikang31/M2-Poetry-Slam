
from template import TemplateGenerator
from text_preprocessor import TextPreprocessor
from utils import load_from_pickle, save_to_pickle
from bag_of_words import BagOfWords
from ngram import NGram

from interactive_poet import InteractivePoet


class PoetrySession: 
    def __init__(self):
        self.poet = InteractivePoet()
        self.current_poem = ""
        self.session_history = []


    def start_session(self):
        print("====Starting a new poetry session.====")

        user_start = input("Enter the starting line for your poem: ")
        self.current_poem += user_start 

        user_input = user_start 


        while True: 
            print("\nCurrent Poem:\n", self.current_poem)

            # Generate Options 
            options = self.poet.generate_continuation_options(
                user_input=user_input,
                num_options=1
            )

            # Present Options 
            print("\nContinuation Options:")
            for i, option in enumerate(options):
                print(f"{i+1}. {option}")

            # Get User Choice
            choice = input("\nSelect an option (1-3) or type 'exit' to end session: ")
            if choice.lower() == 'exit':
                print("Ending poetry session\n")
                self.session_history.append(self.current_poem)
                break

            if choice in ['1', '2', '3']:
                selected_option = options[int(choice)-1]
                self.current_poem += "\n" + selected_option


            user_input = input("Enter additional context or press Enter to continue: ")

            self.session_history.append(self.current_poem)

        print("Final Poem:\n", self.current_poem)
        return self.current_poem

    def reset_session(self):
        self.current_poem = ""
        print("Poetry session has been reset.")

        
if __name__ == "__main__":
    session = PoetrySession()
    session.start_session()

            