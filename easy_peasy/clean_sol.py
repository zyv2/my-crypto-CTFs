from pwn import *


p = remote("mercury.picoctf.net", 20266)

p.recvline_endswith(b'flag!')

flag_enc_str = p.recvline().strip().decode()
flag_len = int(len(flag_enc_str)/2)

key_length = 50000

print("flag :",flag_enc_str)
print("flag length :",flag_len)




my_garbage_input = 'A'*(key_length-flag_len)

p.sendlineafter(b'to encrypt?', my_garbage_input)

p.recvline_contains(b'Here ya go!')

garbage_enc = p.recvline().strip().decode()

my_pt = 'a'*flag_len
p.sendlineafter(b'to encrypt?', my_pt)

# list of int
def xor_list(a, b_str):
    length_a = len(a)
    length_b = len(b_str)
    result = []
    if length_a == length_b:
        for i in range(length_b):
            value = a[i] ^ ord(b_str[i])
            result.append(value)
    return result

def to_list_int(hex_str):
    result = []
    for i in range(0,len(hex_str),2):
        hex = hex_str[i] + hex_str[i+1]
        result.append(int(hex, 16))
    return result


p.recvline_contains(b'Here ya go!')

my_ct = p.recvline().strip().decode()

print(my_pt)
print(my_ct)
print(len(to_list_int(my_ct)))


key = xor_list(to_list_int(my_ct), my_pt)
flag_enc_list = to_list_int(flag_enc_str)
flag = ""
for g in range(32):
    c = flag_enc_list[g] ^ key[g]

    flag+=chr(c)

print(flag)