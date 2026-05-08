import string
from Crypto.Util.number import bytes_to_long, inverse
import math
from pwn import *

p = remote("verbal-sleep.picoctf.net", 64700)

p.recvuntil(b'you like to do?')
p.sendline(b'e')


alphabet_capital = list(string.ascii_uppercase)

# y= (ax+b) mod 26
# x = a^-1(y-b) mod 26


coprime = []

def coprime_get(mod):
    for i in range(0,mod):
        if math.gcd(i,mod) == 1:
            coprime.append(i)
        else:
            pass
coprime_get(26)



cheese_known_p         = "FETA"

p.recvuntil(b'to encrypt?')
p.sendline(cheese_known_p.encode())

p.recvuntil(b'encrypted cheese:')
cheese_known_cipher = p.recvline().decode('utf-8').strip()
C_ind = alphabet_capital.index('F')
c_ind_1 = alphabet_capital.index(cheese_known_cipher[0])
H_ind = alphabet_capital.index('E')
c_ind_2 = alphabet_capital.index(cheese_known_cipher[1])

eq_1 = [C_ind, 1, c_ind_1]
eq_2 = [H_ind, 1, c_ind_2]

# Solving the system of equations to calculate m.
m_1 = -eq_1[0] + eq_2[0]
m_2 = -eq_1[2] + eq_2[2]

if m_2 % m_1 != 0:
    m_3 = pow(m_1, -1, 26)
    m = pow(m_2 * m_3, 1, 26)
else:
    m = pow(m_2 // m_1, 1, 26)

print("\nm =", m)

# Solving the system of equations to calculate b.
b = pow(eq_1[2] - eq_1[0] * m, 1, 26)
print("b =", b)
print()

cheese_2_p = "Mozzarella"
p.recvuntil(b'you like to do?')
p.sendline(b'e')

p.recvuntil(b'to encrypt?')
p.sendline(cheese_2_p.encode())

p.recvuntil(b'encrypted cheese:')
cheese_2_c = p.recvline().decode('utf-8').strip()

p.recvuntil(b'you like to do?')
p.sendline(b'g')
p.recvuntil(b'my encrypted cheese:')

password= p.recvline().decode().strip()


def bruter(cipher, cheese):
    cheese = cheese.lower()
    for a in coprime:
        a_inv = inverse(a,26)
        for c in range(0, 26):
            attempt = ""
            for char in cipher:
                index = alphabet_capital.index(char)
                decipher = int((a_inv*((index-c)) % 26))
                attempt += alphabet_capital[decipher]
            if attempt.lower().__contains__(cheese):
                print(f"Try [{a}][{c}] : {attempt}")
                return a, c

def decrypter(ct, a, b):
    plaintext = ""
    a_inv     = inverse(a, 26)
    for char in ct:
        index = alphabet_capital.index(char)
        dec   = int((a_inv*(index - b)) % 26)
        plaintext += alphabet_capital[dec]
    
    print(f"Try [{a}][{b}] : {plaintext}")
    return plaintext


a,b = bruter(cheese_known_cipher, cheese_known_p)
decrypter(cheese_2_c, a, b)
secret_cheese = decrypter(password, a, b)

p.sendline(secret_cheese.encode())
p.interactive()
p.close()
exit(0)