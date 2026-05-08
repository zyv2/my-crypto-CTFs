from sys import exit
from Crypto.Util.number import bytes_to_long, inverse, long_to_bytes


e = 65537

def gen_key(k):
    """
    Generates RSA key with k bits
    """
    p = 2
    q = 9085647436239981907337821124795431884764285347264920061647153539640836193756613641008528578183580436287115495208013388817167475920106478151623707571714429
    N = p*q
    d = inverse(e, (p-1)*(q-1))

    return ((N,e), d)

def encrypt(pubkey, m):
    N,e = pubkey
    return pow(bytes_to_long(m.encode('utf-8')), e, N)

def dycrypt(_privkey, c, N):
    return pow(c, _privkey, N)

def main(flag):
    pubkey, _privkey = gen_key(1024)
    encrypted = encrypt(pubkey, flag)
    decryption   = dycrypt(_privkey, encrypted, pubkey[0])
    return (pubkey[0], encrypted, decryption)

if __name__ == "__main__":
    flag = open('flag.txt', 'r').read()
    flag = flag.strip()
    print("Flag : ",flag.encode("utf-8"))
    print("Flag_long : ", bytes_to_long(flag.encode("utf-8")))
    N, cypher, plaintext  = main(flag)
    print("N:", N)
    print("e:", e)
    print("cyphertext:", cypher)
    print("plaintext:", long_to_bytes(plaintext))
    exit()

