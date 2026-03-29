#Take one - failure. Only shifted my uppercase letters
# import string

""" def ceasar_cipher():
    plain_text = input(str("What would you like to encrypt? "))

    upper_shift = 3
    upper_shift %= 26

    lower_shift = 3
    lower_shift %= 26

    lower_alphabet = string.ascii_lowercase
    lower_shifted = lower_alphabet[lower_shift:] + lower_alphabet[:lower_shift]
    table = str.maketrans(lower_alphabet, lower_shifted)

    upper_alphabet = string.ascii_uppercase
    upper_shifted = upper_alphabet[upper_shift:] + upper_alphabet[:upper_shift]
    table = str.maketrans(upper_alphabet, upper_shifted)


    encrypted = plain_text.translate(table)
    
    print(encrypted)

ceasar_cipher() """

""" Take 2 : need to finish
import string

def ceasar (text, shift, alphabets):

    def shift_alphabet (alphabet):
        return alphabet[shift:] + alphabet[:shift]
    
    shifted_alphabets = tuple(map(shift_alphabet, alphabets))
    final_alphabet = ''.join(alphabets)
    final_shifted_alphabets = ''.join(shifted_alphabets)
    table = str.maketrans(final_alphabet, final_shifted_alphabets)
    return  """

def ceaser_cipher():
    uncoded_entry = input(str("What needs to be coded? "))
    shift = 3
    coded_entry = ""

    for entry in range(len(uncoded_entry)):
        char = uncoded_entry[entry]

        if (char.isupper()):
            coded_entry += chr((ord(char)+ shift -65) % 26+ 65)
        elif (char.islower()):
            coded_entry += chr((ord(char)+ shift -97) % 26+ 97)
        else:
            coded_entry += char
    print(f"Your text was : {uncoded_entry}.")
    print(f"The coded text is : {coded_entry}")
    
ceaser_cipher()    
