

import string



def atbash_cipher(pt):
    alphabet = string.ascii_lowercase
    plaintext = ""
    char_capital = False
    for char in pt:
        try:
            index = alphabet.index(char.lower())
            c = alphabet[(-index-1) % 26]
            if char.isupper():
                plaintext+= c.upper()
            else:
                plaintext+= c        
        except Exception as e:

            plaintext+= char
    return plaintext


test = r"krxlXGU{zgyzhs_xizxp_05y2z65z}"
print(test)
flag = atbash_cipher(test)
print(flag)
