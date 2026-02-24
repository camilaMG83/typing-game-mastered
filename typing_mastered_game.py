import random

def typing_mastergame():
   
    words = [
        "chiaroscurist", "anachronism", "onomatopoeia", "appoggiatura", "embarrassment",
        "staphylococci", "bureaucracy", "supercalifragilisticexpialidocious", "autochthonous", "diaphanousa",
        "conscience", "anachronism", "pharaoh", "garrulouss", "maintenance"
  ]

    random.shuffle(words)

    mistakes = 0  
    total_words = len(words)

    for word in words:
        print("\nType this word:")
        print(word)

        user_input = input("Your answer: ")

        if user_input == word:
            print("GOOD JOB!")
        else:
            print("Incorrect!")
            mistakes += 1

    correct_words = total_words - mistakes
    accuracy = (correct_words / total_words) * 100

    print("\nGame Over")
    print(f"Mistakes: {mistakes}")
    print(f"Accuracy: {accuracy:.2f}%")

typing_mastergame()

