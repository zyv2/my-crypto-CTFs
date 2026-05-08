import string

def find_username(username, file):
    with open(file, 'r') as f:
        index = 0
        for line in f.readlines():
            line = line.strip()
            if line == username:
                return index
            else:
                index+=1
                continue
def find_pass(username, passfile, userfile):
    index = find_username(username, userfile)
    i = 0
    with open(passfile, 'r') as f :
        while i != index:
            f.readline()
            i+=1
        return f.readline().strip(), username

password, username = find_pass('cultiris', r"passwords.txt", r"usernames.txt")


def key_finder(ct, known_text, size):
    alphabet = string.ascii_letters
    old = None
    for i in range(size):
        ct_char = alphabet.index(ct[i].lower())
        known_text_char = alphabet.index(known_text[i].lower())
        key = abs(ct_char - known_text_char)
        if old != None and old != key:
            return -1
        old = key
    return old

def rotation(ct, key):
    alphabet = string.ascii_lowercase
    plaintext = ""
    j = 0
    for i in range(len(ct)): 
        try:
            index = alphabet.index(ct[i].lower())
            c = alphabet[(index - key) % 26]
            if ct[i].isupper():
                plaintext+= c.upper()
                j+=1
            else:
                plaintext+= c
                j+=1        
        except Exception as e:
            plaintext+= ct[i]

    return plaintext

key = key_finder(password, 'pico', 4)

flag = rotation(password, key)
print(flag)