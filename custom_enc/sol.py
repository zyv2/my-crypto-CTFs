a = 97
b = 22
cipher = [151146, 1158786, 1276344, 1360314, 1427490, 1377108, 1074816, 1074816, 386262, 705348, 0, 1393902, 352674, 83970, 1141992, 0, 369468, 1444284, 16794, 1041228, 403056, 453438, 100764, 100764, 285498, 100764, 436644, 856494, 537408, 822906, 436644, 117558, 201528, 285498]
text_key = "trudeau"


def generate_p(a):
    return 97

def generate_g(b):
    return 31


def key(g, a, b, p):
    u = pow(g, a, p)
    v = pow(g, b, p)
    key = pow(u, b, p)
    b_key = pow(v, a, p)
    if key == b_key:
        return b_key
    else:
        return -1

g = generate_g(b)
p = generate_p(a)

key1 = key(g, a, b, p)

def decrypt(ct, key):
    pt = []
    # ct array of int 
    for char in ct :
        pt.append(int(char / (key * 311)))
    return pt

pt_semi = decrypt(cipher, key1)

print(pt_semi)

def dynamic_decryption(semi_pt, text_key):
    pt = ""
    key_len = len(text_key)
    for i in range(len(semi_pt)-1, -1, -1):
        xored_value = semi_pt[i] ^ ord(text_key[i % key_len])
        pt+= chr(xored_value)
    return pt

pt = dynamic_decryption(pt_semi, text_key)

print(pt)