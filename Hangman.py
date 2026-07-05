import random
import sys

HANGMAN_PICS = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

def play_hangman():
    words_with_hints = {
        "python": "A popular programming language or a snake",
        "apple": "A red or green fruit",
        "ocean": "A large body of saltwater",
        "tiger": "A large wild cat with stripes",
        "robot": "A machine that can perform tasks automatically",
        "keyboard": "You type on this",
        "laptop": "A portable computer",
        "monitor": "A display screen",
        "developer": "Someone who writes code",
        "software": "Programs that run on a computer",
        "hardware": "Physical parts of a computer",
        "internet": "Global network of computers",
        "database": "Organized collection of data",
        "challenge": "A difficult task",
        "victory": "Winning a game or competition",
        "mountain": "A very tall landform",
        "sunshine": "Light from the sun",
        "dog": "Man's best friend",
        "cat": "Meow",
        "bird": "Animal with feathers that flies",
        "car": "Four-wheeled vehicle",
        "house": "A place where people live",
        "moon": "Natural satellite of the Earth",
        "sun": "The star around which the earth orbits",
        "book": "Has pages and is for reading",
        "photosynthesis": "Process by which plants use sunlight to synthesize foods",
        "encyclopedia": "A book or set of books giving information on many subjects",
        "hippopotamus": "A large thick-skinned semiaquatic African mammal",
        "extraterrestrial": "Originating or existing outside the earth or its atmosphere",
        "chrysanthemum": "A popular flower with many small petals",
        "unbelievable": "Not able to be believed; unlikely to be true",
        "metamorphosis": "The process of transformation from an immature form to an adult form"}
    
    word, hint = random.choice(list(words_with_hints.items()))
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print('=' * 35)
    print("     Welcome to Hangman! 🎉")
    print('=' * 35)

    while incorrect_guesses < max_attempts:
        display_word = "".join([letter + " " if letter in guessed_letters else "_ " for letter in word])
        
        print(HANGMAN_PICS[incorrect_guesses])
        print("\nHint:", hint)
        print("Word:", display_word)
        print("Incorrect guesses left:", max_attempts - incorrect_guesses)
        
        wrong_guesses = [letter for letter in guessed_letters if letter not in word]
        if wrong_guesses:
            print("Wrong guesses so far:", ", ".join(wrong_guesses))
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word:", word)
            return

        try:
            guess = input("\nEnter a letter: ").lower().strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGame interrupted. Exiting...")
            sys.exit()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single alphabet.")
            continue
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)
        if guess not in word:
            incorrect_guesses += 1
            print("❌ Wrong guess!")
        else:
            print("✅ Good guess!")

    print(HANGMAN_PICS[incorrect_guesses])
    print("\n💀 Game Over!")
    print("The word was:", word)

def main():
    while True:
        play_hangman()
        try:
            play_again = input("\nDo you want to play again? (y/n): ").lower().strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nExiting...")
            break
        if play_again != 'y':
            print("Thanks for playing! Goodbye. 👋")
            break

if __name__ == "__main__":
    main()