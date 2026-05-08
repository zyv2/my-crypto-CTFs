# set: 1-26 are the alphabet
# 27-36 are the decimal digits
# 37 is an underscore.


# Take each number mod 41 and find the modular inverse for the result. 
from Crypto.Util.number import inverse
import string
ct = "268 413 438 313 426 337 272 188 392 338 77 332 139 113 92 239 247 120 419 72 295 190 131".split(' ')
ct_list = []

for el in ct :
    ct_list.append(int(el))



def decryt_mod(ct, mod):
    alpha = string.ascii_uppercase
    pt = []
    for x in ct:
        pt_num = inverse((x % mod), mod)
        print(pt_num)
        try:    
            pt.append(alpha[pt_num -1 ])
        except Exception:
            if pt_num in range(27,37):
                pt.append(str(pt_num - 27))
            else:
                pt.append('_')
    return ''.join(pt)


flag = decryt_mod(ct_list, 41)

print(flag)

    
    