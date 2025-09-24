import pandas

#TODO 1. Create a dictionary in this format:
nato_df = pandas.read_csv("./nato_phonetic_alphabet.csv")
nato_dict = { row.letter : row.code for (index, row) in nato_df.iterrows() }

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
word = input("please enter a word: ").upper()
letters = [n for n in word]
print(letters)
letters_natoword = [nato_dict[n] for n in word]
print(letters_natoword)
