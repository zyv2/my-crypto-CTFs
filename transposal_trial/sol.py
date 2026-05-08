

flag = r"heTfl g as iicpCTo{7F4NRP051N5_16_35P3X51N3_V091B0AE}2"
base = r"the flag is picoCTF"

def split_blocks(ct):
    j = 0
    ct_list = []
    block = []
    for i in range(len(ct)):
        if j == 2:
            block.append(ct[i])
            ct_list.append(block)
            block = []
            j = 0
        else:
            block.append(ct[i])
            j+=1
    return ct_list

def traspose(ct):
    for i in range(0,len(ct)-1):
        if i == 0:
            continue
        else:
            current = ct[i].pop()
            next = ct[i+1].pop()
            ct[i].append(next)
            ct[i+1].append(current)
    return ct

def delist(list):
    s = ""
    for index in list:
        for item in index:
            s += "".join(item)

    return s

pt = split_blocks(flag)

pt_final = delist(traspose(pt))
print(pt_final)
print(flag)
