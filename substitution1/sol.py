import string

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
    while 1:
        if dc:  # Check if the dictionary is not empty
            item_max = max(dc, key=lambda k: dc[k])  # Get the key with the max value
            char = dc.pop(item_max)
            print(f"{item_max}, {char}")
        else:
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
#       a    b    c    d    e    f    g    h    i    j    k    l    m    n    o    p    q    r    s    t    u    v    w    x    y    z 
key = ['O', 'H', 'S', 'F', 'U', 'T', 'W', 'N', 'Z', 'V', 'L', 'X', 'E', 'G', 'K', 'B', 'Q', 'A', 'J', 'Y', 'D', 'I', 'R', 'C', 'M', 'P']

# bzskSYT
ct = \
r"""isnfnnpctitnznfmxhisnfwnxxntimjxctsnascdstushhxuhgqbinftnubfciruhgqnicichktckuxbackdurjnfqmifchimkabturjnfusmxxnkdnisntnuhgqnicichktehubtqfcgmfcxrhktrtingtmagckctifmichkebkamgnkimxtwscusmfnznfrbtnebxmkagmfonimjxntocxxtshwnznfwnjnxcnznisnqfhqnfqbfqhtnhemscdstushhxuhgqbinftnubfciruhgqnicichkctkhihkxrihinmuszmxbmjxntocxxtjbimxthihdnitibankitckinfntinackmkanpucinamjhbiuhgqbinftucnkunanenktcznuhgqnicichktmfnheinkxmjhfchbtmeemcftmkauhgnahwkihfbkkckdusnuoxctitmkanpnubickduhkecdtufcqitheenktnhkisnhisnfsmkactsnmzcxrehubtnahknpqxhfmichkmkacgqfhzctmichkmkaheinksmtnxngnkitheqxmrwnjnxcnznmuhgqnicichkihbusckdhkisnheenktcznnxngnkitheuhgqbinftnubfcirctisnfnehfnmjniinfznscuxnehfinusnzmkdnxctgihtibankitckmgnfcumkscdstushhxtebfisnfwnjnxcnznismimkbkanftimkackdheheenktczninuskcvbntctnttnkicmxehfghbkickdmkneenuicznanenktnmkaismiisnihhxtmkauhkecdbfmichkehubtnkuhbkinfnackanenktcznuhgqnicichktahntkhixnmatibankitihokhwisncfnkngrmtneenuicznxrmtinmusckdisngihmuicznxrisckoxconmkmiimuonfqcuhuiectmkheenktcznxrhfcnkinascdstushhxuhgqbinftnubfciruhgqnicichkismitnnotihdnknfminckinfntickuhgqbinftucnkunmghkdscdstushhxnftinmusckdisngnkhbdsmjhbiuhgqbinftnubfcirihqcvbnisncfubfchtcirghiczmickdisngihnpqxhfnhkisncfhwkmkankmjxckdisngihjniinfanenkaisncfgmusckntisnexmdctqcuhUIE{K6F4G_4K41R515_15_73A10B5_702E03EU}
"""




study = frequency_analysis(ct)
pt = sub_decipher(ct,key)
print_result(study)

print(pt)
