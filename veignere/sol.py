import string
ct = r"rgnoDVD{O0NU_WQ3_G1G3O3T3_A1AH3S_f85729e7}"

def rotation(ct, key):
    alphabet = string.ascii_lowercase
    plaintext = ""
    j = 0
    for i in range(len(ct)): 
        try:
            index = alphabet.index(ct[i].lower())
            index_key = alphabet.index(key[j % len(key)].lower())
            print(key[j % len(key)], " j : ", j)
            c = alphabet[(index - index_key) % 26]
            if ct[i].isupper():
                plaintext+= c.upper()
                j+=1
            else:
                plaintext+= c
                j+=1        
        except Exception as e:
            plaintext+= ct[i]

    return plaintext

key = "CYLAB"
flag = rotation(ct, key)
print(ct)
print(flag)