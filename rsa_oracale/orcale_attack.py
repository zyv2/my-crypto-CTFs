from Crypto.Util.number import bytes_to_long, inverse, long_to_bytes
import math
# # phi(n) = (p-1) * (q-1)
# # key = inverse(e mod phi(n) )
# # #decryption
# # P = c^(key) mod n
# C1 = P1 ^ e mod n
# C2 = P2 ^ e mod n

# key size = 512

# Intercept a target ciphertext c ≡ mᵉ mod N.

# Choose a known plaintext r (e.g., r = 2).

# Ask the oracle to encrypt r → get c' ≡ rᵉ mod N.

# Compute c * c' ≡ (m * r)ᵉ mod N.

# Send (c * c') to the decryption oracle (if available) → get m * r mod N.

# Recover m by computing m ≡ (m * r) * r⁻¹ mod N

password = 3567252736412634555920569398403787395170577668834666742330267390011828943495692402033350307843527370186546259265692029368644049938630024394169760506488003
cipher = "Salted__u�ؗo�3a�����&w"

e = 65537
N = 5507598452356422225755194020880876452588463543445995226287547479009566151786764261801368190219042978883834809435145954028371516656752643743433517325277971

m1 = bytes_to_long("ziad".encode())
c1 = pow(m1, e, N)


r = 2
c_dash = pow(r, e, N)
# password * c1 = (m * r)^e mod n
c_star = c_dash * password
# print(c_star)
# decrypt it
m_star = 0x66666272c6

r_inv = inverse(r, N)
m_recovered = (m_star * r_inv) % N

print(long_to_bytes(m_recovered).decode("utf-8"))

flag  = pow(bytes_to_long(cipher.encode('utf-8')), m_recovered, N)

print(cipher.encode().hex())