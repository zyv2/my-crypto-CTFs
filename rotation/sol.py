import string

def rotation(ct):
    alphabet = string.ascii_lowercase
    plaintext = ""

    for char in ct:
        try:
            index = alphabet.index(char.lower())
            c = alphabet[(index-8) % 26]
            if char.isupper():
                plaintext+= c.upper()
            else:
                plaintext+= c        
        except Exception as e:

            plaintext+= char
    return plaintext
ct = r"xqkwKBN{z0bib1wv_l3kzgxb3l_429in00n}"

pt = rotation(ct)

table = string.ascii_lowercase

print(table.index('p'),'===', table.index('x'), '====', table.index('p')-table.index('x'))

print(pt)


