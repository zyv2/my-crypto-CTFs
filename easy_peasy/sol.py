import string
string.ascii_lowercase

from pwn import *

def enc(p, k):

    return "{:02x}".format(ord(p) ^ k)

def proc_cipher(c):
    chars = list(c)
    for i in range(0, int(len(chars)/2)):
        chars[i] += chars.pop(i+1)
    return chars

def proc_pt(pt):
    chars = []
    for i in range(0, len(pt)):
        hex_char = "{:02x}".format(ord(pt[i]))
        chars.append(hex_char)
    return chars

def decrypt(p, k):

    return "{:c}".format(int(p, 16) ^ k)


def joiner(list):
    return ("".join(element for element in list))

def key_analyzer(ct, pt):
    if len(ct) == len(pt):
        length = len(ct)
        key_list = []
        for i in range(length):
            key = int(ct[i], 16) ^ int(pt[i], 16)
            key_list.append(key)

        return key_list

    else:
        return -1
# Since the pad is reused
# flag_enc = flag xor key
# my_c_enc = my_c xor key
# flag_enc xor my_c_enc = flag xor my_c
# Since we know the other plaintext of my_c_enc we can recover flag by
# flag = flag_enc ^ my_c_enc ^ my_c

# enc_flag = "5b1e564b6e415c0e394e0401384b08553a4e5c597b6d4a5c5a684d50013d6e4b".encode()
# my_c_enc = "00543f1c5d003b10085b3714090a330849112f0c1643114a2502"
# my_c     = "abcdefghijklmnopqrstuvwxyz"

# key = "v3$%QP=[xW>W4H+8/.2sX".encode()
# enc_flag_list = proc_cipher(enc_flag)
# my_c_enc_list = proc_cipher(my_c_enc)
# pt_list = proc_pt(my_c)
# def zero_list(size):
#     zero_list = []
#     for i in range(size):
#         zero_list.append(1)
#     return zero_list
def check_check(real_flag_ct, canidate_pt, key):
    
    canidate_ct = "".join(list(map(enc, canidate_pt, key)))
    
    if canidate_ct == real_flag_ct:
        
        return 1
    else:
        return 0
p = remote("mercury.picoctf.net", 20266)

p.recvline_endswith(b'flag!')

flag_enc = p.recvline().strip()

pad_list = []
key = []
i = 0

    

# input to go back to the begining of the pad
p.recvuntil(b'to encrypt?')

my_garbage_input = 'A'*49968
p.sendline(my_garbage_input.encode())
p.recvline_contains(b'Here ya go!')

garbage_enc = p.recvline().strip().decode()
# my_enc_c_list = proc_cipher(my_enc_c)
# my_c_list = proc_pt(my_c)
# canidate_key = key_analyzer(my_c_list, my_enc_c_list)
# # print(f"key{i} = {canidate_key}")
p.recvuntil(b'to encrypt?')
my_input_to_extract_key = 'X'*32
print(my_input_to_extract_key)
p.sendline(my_input_to_extract_key.encode())
p.recvline_contains(b'Here ya go!')

my_input_to_extract_key_list = proc_pt(my_input_to_extract_key)
print(my_input_to_extract_key_list)
my_enc_c = p.recvline().strip().decode()
my_enc_c_list = proc_cipher(my_enc_c)
print(my_enc_c)
print(my_enc_c_list)
canidate_key = key_analyzer(my_input_to_extract_key_list, my_enc_c_list)
print("key : ",canidate_key)

print(flag_enc)
print(proc_cipher(flag_enc.decode()))
flag_canidate = "".join(list(map(decrypt, proc_cipher(flag_enc.decode()), canidate_key)))

print("picoCTF{",joiner(flag_canidate),'}')
# canidate_pt = "".join(list(map(decrypt, flag_enc, canidate_key)))
# if check_check(flag_enc, canidate_pt, canidate_key):
#     print(f"[ + ] Found the flag : {canidate_pt} with key {canidate_key}")
#     break
# else:
#     print(f"Failed attempt [{i}]: {canidate_pt}")
# os.system('cls' if os.name == 'nt' else 'clear')
        
# my_c = string.ascii_lowercase + "123456"

# key = [97, 54, 92, 120, 56, 102, 92, 120, 97, 49, 92, 120, 100, 100, 92, 120, 56, 99, 92, 120, 99, 53, 102, 50, 92, 120, 101, 53, 45, 51, 92, 120]

# real_ct = "".join(list(map(enc, my_c, key)))

# print(joiner(real_ct))
# if check_check(real_ct, my_c, key):
#     print("works")

# print(f"Key List in iter {i}: \n{key_list}\n", flush=True)
