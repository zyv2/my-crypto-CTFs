import string
from Crypto.Util.number import inverse

from itertools import combinations
flag_enc = "UFJKXQZQUNB"
key = "SOLVECRYPTO"
table_key = \
""" 0 1 2 3 4 5 6 7 8 9 10 11 
    A B C D E F G H I J K L M N O P Q R S T U V W X Y Z 
+------------------------------------------------------
A | A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
B | B C D E F G H I J K L M N O P Q R S T U V W X Y Z A
C | C D E F G H I J K L M N O P Q R S T U V W X Y Z A B
D | D E F G H I J K L M N O P Q R S T U V W X Y Z A B C
E | E F G H I J K L M N O P Q R S T U V W X Y Z A B C D
F | F G H I J K L M N O P Q R S T U V W X Y Z A B C D E
G | G H I J K L M N O P Q R S T U V W X Y Z A B C D E F
H | H I J K L M N O P Q R S T U V W X Y Z A B C D E F G
I | I J K L M N O P Q R S T U V W X Y Z A B C D E F G H
J | J K L M N O P Q R S T U V W X Y Z A B C D E F G H I
K | K L M N O P Q R S T U V W X Y Z A B C D E F G H I J
L | L M N O P Q R S T U V W X Y Z A B C D E F G H I J K
M | M N O P Q R S T U V W X Y Z A B C D E F G H I J K L
N | N O P Q R S T U V W X Y Z A B C D E F G H I J K L M
O | O P Q R S T U V W X Y Z A B C D E F G H I J K L M N   o + F = R > o - f 
P | P Q R S T U V W X Y Z A B C D E F G H I J K L M N O
Q | Q R S T U V W X Y Z A B C D E F G H I J K L M N O P
R | R S T U V W X Y Z A B C D E F G H I J K L M N O P Q  
S | S T U V W X Y Z A B C D E F G H I J K L M N O P Q R   s + u = c
T | T U V W X Y Z A B C D E F G H I J K L M N O P Q R S
U | U V W X Y Z A B C D E F G H I J K L M N O P Q R S T
V | V W X Y Z A B C D E F G H I J K L M N O P Q R S T U
W | W X Y Z A B C D E F G H I J K L M N O P Q R S T U V
X | X Y Z A B C D E F G H I J K L M N O P Q R S T U V W
Y | Y Z A B C D E F G H I J K L M N O P Q R S T U V W X
Z | Z A B C D E F G H I J K L M N O P Q R S T U V W X Y
""" 

def map_table(row, col):
    alphabet = string.ascii_uppercase
    try:
        index_row = alphabet.index(row)
        index_col = alphabet.index(col)
        return alphabet[(index_col+index_row) % 26]
    except Exception:
        return -1
    
def decipher(key, ct):
    flag = ""
    for i in range(11):
        for char in string.ascii_uppercase:
            canidate = map_table(key[i],char)
            if canidate == ct[i]:
                flag += char
            else:
                pass 
    return flag

# key + pt mod 26 = ct

def imporved_decipher(key, ct):
    alphabet = string.ascii_uppercase
    try:
        index_row = alphabet.index(key)
        index_col = alphabet.index(ct)

        print(index_col)
        print(index_row)
        print('-'*50)
        
        return alphabet[index_col-index_row]
    except Exception:
        return -1

curly = '{'
curly2= '}'
# flag = decipher(key, flag_enc)

print(flag_enc)
print(key)
# print(flag)

# print(len(flag))
# print(f"picoCTF{curly}{flag}{curly2}")

imp_flag = ""
for i in range(11):
    char = imporved_decipher(key[i], flag_enc[i])
    imp_flag+=char
    print(char)

print(imp_flag)