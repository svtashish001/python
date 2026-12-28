character = input("Enter a single letter: ").strip()

if len(character) != 1 or character.lower() not in "abcdefghijklmnopqrstuvwxyz":
    print("Please enter one English letter.")
elif character.lower() in "aeiou":
    print("It is a vowel.")
else:
    print("It is a consonant.")
