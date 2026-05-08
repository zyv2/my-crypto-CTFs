import string
string.ascii_lowercase

alphabet_small = list(string.ascii_lowercase)
alphabet_capital = list(string.ascii_uppercase)

flag = r"wpjvJAM{jhlzhy_k3jy9wa3k_m0212758}"

def ceaser(flag, key):

    
    deciphered_flag = ""
    for char in flag:
        size_flag = char.islower()
        try:
            if size_flag:
                real_char = (alphabet_small.index(char) - key) % 26
                deciphered_flag += alphabet_small[real_char]
            else:
                real_char = (alphabet_capital.index(char) - key) % 26
                deciphered_flag += alphabet_small[real_char]
        except:
            deciphered_flag += char
    return deciphered_flag    



print(ceaser(flag, 7))