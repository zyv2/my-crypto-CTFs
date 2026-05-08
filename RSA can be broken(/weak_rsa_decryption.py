
from sys import exit
from Crypto.Util.number import *
from pwn import *

s = remote("verbal-sleep.picoctf.net", 58750)

s.recvuntil(b'N:')
N = int(s.recvline().strip())
print("N : ", N)

# e
s.recvline()
e = 65537

s.recvuntil(b'cyphertext:')
c = int(s.recvline().strip())
print("cipher : ", c)


p = 2
q = N//2
print("q : ", q)
# # phi(n) = (p-1) * (q-1)
# # key = inverse(e mod phi(n) )
# # #decryption
# # P = c^(key) mod n

def modInverse(e, phi):
    for d in range(2, phi):
        if (e * d) % phi == 1:
            return d
        print("d : ", d , "failed")
    return -1

def gen_key(p, q):
    """
    Generates RSA key with k bits
    """
    phi_n = (p-1) * (q-1)
    d = inverse(e, phi_n)

    return d

def decryption(ciphertext, key, N):
    return pow(ciphertext, key, N)

key = gen_key(p, q)


plaintext = decryption(c, key, N)

print(long_to_bytes(plaintext).decode('utf-8', errors='ignore')) 
