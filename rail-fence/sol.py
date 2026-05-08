def rail_generator(pt, start, steps):
    result = []
    for i in range(start, len(pt), steps+1):
        result.append(pt[i])
        
    return result

def fence_enc(pt, rail):
    rows = []
    pt_list = list(pt.replace(' ', ''))
    print(pt_list)
    next_row = (rail * 2) - 3 
    for i in range(rail):
        if next_row < 1:
            next_row = (rail * 2) - 3
        rows.append(rail_generator(pt_list, i, next_row))
        next_row -=2
    return rows

def fence_dec(ct, rail, ct_size):


    pt = [''] * (ct_size+20)
    print(len(pt))
    print(ct)

    row_gap = (rail * 2) - 3
    for i in range(rail):
        next_char = i
        if row_gap < 1 :
            row_gap = (rail * 2) - 3
        for element in ct[i]:
            print(element,next_char)
            pt[next_char] = element
            next_char+=row_gap+1

        print(pt)
        row_gap-= 2


    return "".join(pt)

def rail_dec(ct, rail, size):
    pt = ""
    y = 0
    for i in range(0, 20):
        try:

            pt += ct[0][i]
        except:
            break
        try:
            pt += ct[1][y]
            pt += ct[2][y]
            pt += ct[3][i]
            pt += ct[2][y+1]
            pt += ct[1][y+1]
        except:
            pass

        y+=2

    return pt


ct = "Ta _7N6DDDhlg:W3D_H3C31N__0D3ef sHR053F38N43D0F i33___NA"
pt =  "WE ARE DISCOVERED RUN AT ONCE"
ct_list = []

ct_list.append(ct[:10])

ct_list.append(ct[10: 29 ])
ct_list.append(ct[29:  -9])
ct_list.append(ct[-9:])


flag = rail_dec(ct_list, 4, len(ct))

print(flag)


