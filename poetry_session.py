"""
poetry_session.py
Mingi Kang

PoetrySession class to manage interactive poetry generation sessions. For testing purposes, use the start_session() method to run a console-based interaction on the terminal. For other uses, the class provides API methods to start a session, generate continuation options, update the poem, and get the current poem. 
"""
from template import TemplateGenerator
from text_preprocessor import TextPreprocessor
from bag_of_words import BagOfWords
from ngram import NGram
from interactive_poet import InteractivePoet

class PoetrySession: 
    def __init__(self):
        self.poet = InteractivePoet()
        self.current_poem = ""
        self.session_history = []
        self.previous_poems = [] 

    def api_start_session(self, user_start):
        """Start a new session with a starting line."""
        self.current_poem = user_start if user_start else ""
        self.session_history = [self.current_poem]

    def api_generate_options(self, user_input=None):
        """Generate continuation options based on input or current poem context."""
        context = user_input
        if not context or not context.strip():
            if self.current_poem:
                context = self.current_poem.strip().split('\n')[-1]
            else:
                context = "" 
                
        return self.poet.generate_continuations_with_coherence(
            user_input=context,
            num_options=3
        )

    def api_update_poem(self, text):
        """Add provided text to the current poem."""            
        if self.current_poem:
            self.current_poem += "\n" + text
        else:
            self.current_poem = text
            
        self.session_history.append(self.current_poem)
        return self.current_poem

    def api_get_poem(self):
        """Get the full current poem."""
        return self.current_poem

    def start_session(self):
        """Start an interactive Poetry Session in the console."""
        print("====Starting a new poetry session.====")

        user_input = input("Enter the starting line for your poem: ")
        if self.current_poem == "" and user_input.strip() != "":
            self.current_poem = user_input 
        else: 
            user_input = self.current_poem

        while True: 
            print("\nCurrent Poem:\n", self.current_poem)

            options = self.poet.generate_continuations_with_coherence(
                user_input=user_input,
                num_options=3
            )

            # Present Options 
            print("\nContinuation Options:")
            for i, option in enumerate(options):
                print(f"{i+1}. {option}")

            # Get User Choice
            choice = input("\nSelect an option (1-5) or type 'exit' to end session: ")
            if choice.lower() == 'exit':
                print("Ending poetry session\n")
                self.session_history.append(self.current_poem)
                break

            if choice.isdigit() and 1 <= int(choice) <= len(options):
                selected_option = options[int(choice)-1]
                self.current_poem += "\n" + selected_option
            else:
                print(f"Invalid selection. Please choose 1-{len(options)}, or 'exit'.")
                continue

            # Additional user input
            user_input = input("Enter additional context or press Enter to continue or type 'exit' to end session: ")

            if user_input.lower() == 'exit':
                print("Ending poetry session\n")
                self.session_history.append(self.current_poem)
                break

            self.current_poem += "\n" + user_input

            if not user_input.strip():
                user_input = self.current_poem

            self.session_history.append(self.current_poem)

        print("Final Poem:\n", self.current_poem)
        self.previous_poems.append(self.current_poem)
        
        return self.current_poem

    def reset_session(self):
        """Reset the poetry session for a new start."""
        self.current_poem = ""
        self.session_history = [] 
        print("Poetry session has been reset.")

if __name__ == "__main__":
    from utils import load_from_pickle
    session = load_from_pickle("Pickle/poetry_session.pkl")
    session.start_session()


# The sun was setting in the west while it rained lightly
# Colors filled the sky with vivid views of bright delight
