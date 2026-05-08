import secrets
import string
key = ""

for _ in range(32):
    key+=secrets.choice(string.ascii_uppercase)
print(key)
print(len(key))
print(chr(98^0x3d))

key = [98, 39, 102, 124, 92, 120, 101, 56, 92, 120, 98, 54, 92, 120, 49, 98, 92, 120, 57, 56, 75, 92, 120, 100, 56, 92, 120, 97, 54, 94, 92, 120]
flag_enc = "5b1e564b6e415c0e394e0401384b08553a4e5c597b6d4a5c5a684d50013d6e4b"
# 5b1e564b6e415c0e394e0401384b08553a4e5c597b6d4a5c5a684d50013d6e4b
# for k in key:
flag_enc_list = []
for i in range(0,int(32*2),2):
    hex = flag_enc[i] + flag_enc[i+1]
    flag_enc_list.append(int(hex, 16))
print(key)
print(flag_enc_list)
print(len(key), len(flag_enc_list))

flag = ""
for x in range(32):
    char = key[x] ^ flag_enc_list[x]
    print(char)

print(flag)

print(0x58 ^ 0x3a)