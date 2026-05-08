
import string

key = "OHNFUMWSVZLXEGCPTAJDYIRKQB"

ct = \
r"""
Suauypcg Xuwaogf oacju, rvds o waoiu ogf jdoduxq ova, ogf hacywsd eu dsu huudxu
mace o wxojj noju vg rsvns vd roj ugnxcjuf. Vd roj o huoydvmyx jnoaohouyj, ogf, od
dsod dveu, yglgcrg dc godyaoxvjdj—cm ncyaju o wauod pavbu vg o jnvugdvmvn pcvgd
cm ivur. Dsuau ruau drc acygf hxonl jpcdj guoa cgu ukdauevdq cm dsu honl, ogf o
xcgw cgu guoa dsu cdsua. Dsu jnoxuj ruau uknuufvgwxq soaf ogf wxcjjq, rvds oxx dsu
oppuoaognu cm hyagvjsuf wcxf. Dsu ruvwsd cm dsu vgjund roj iuaq aueoalohxu, ogf,
dolvgw oxx dsvgwj vgdc ncgjvfuaodvcg, V ncyxf soafxq hxoeu Zypvdua mca svj cpvgvcg
aujpundvgw vd.

Dsu mxow vj: pvncNDM{5YH5717Y710G_3I0XY710G_03055505}
"""
def frequency_analysis(ct):
    alphabit = string.ascii_lowercase
    freq_list = dict()
    for char in ct:
        try:
            index = alphabit.index(char.lower())
        except Exception:
            continue
        if freq_list.get(alphabit[index]) != None:
           freq_list[alphabit[index]] += 1
        else:
            freq_list[alphabit[index]] = 1
    return freq_list

def print_result(dc):
    max_value = 0
    item_max = None
    while 1:
        if dc:  # Check if the dictionary is not empty
            item_max = max(dc, key=lambda k: dc[k])  # Get the key with the max value
            char = dc.pop(item_max)
            print(f"{item_max}, {char}")
        else:
            print("Done")
            break


def sub_decipher(ct, key):
    alphabit = string.ascii_uppercase
    key_table = list(key)
    pt = ""
    for char in ct:
        try:
            index_key = key_table.index(char.upper())
        except:
            pt+= char
            continue
        if char.islower():
            pt+= alphabit[index_key].lower()
        else:
            pt+= alphabit[index_key]

    return pt




pt = sub_decipher(ct,key)

print(pt)