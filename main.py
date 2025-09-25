import pandas

# Create a dictionary in this format:
nato_df = pandas.read_csv("./nato_phonetic_alphabet.csv")
nato_dict = { row.letter : row.code for (index, row) in nato_df.iterrows() }

# Create a list of the phonetic code words from a word that the user inputs.
while True:
    word = input("please enter a word: ").upper()
    letters = [n for n in word]
    try:
        letters_natoword = [nato_dict[n] for n in word]
        break
    except:
        print("Sorry, only letters in the alphabet please")

print(letters_natoword)
