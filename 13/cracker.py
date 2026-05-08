import string
string.ascii_lowercase

alphabet_small = list(string.ascii_lowercase)
alphabet_capital = list(string.ascii_uppercase)
print()

def rot13(cipher):
    deciphered_flag = ""
    for char in cipher:
        size_flag = char.isupper()

        try:
            if size_flag:
                index_of_char = alphabet_capital.index(char)
                pass
            else:
                index_of_char = alphabet_small.index(char)
            
            rot13_index = (index_of_char+13) % 26
            if size_flag:
                deciphered_flag += alphabet_capital[rot13_index]
            else:
                deciphered_flag += alphabet_small[rot13_index]
        except Exception as e:
            deciphered_flag += char
        
    return deciphered_flag


flag = r"cvpbPGS{arkg_gvzr_V'yy_gel_2_ebhaqf_bs_ebg13_hyLicInt}"

print(rot13(flag))