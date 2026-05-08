
import string
string.ascii_lowercase

key = list(string.ascii_uppercase)
print(key)

def decipher(arr):
    pass

numbers = [16, 9, 3, 15, 3, 20, 6, 0, 20, 8, 5, 14, 21, 13, 2, 5, 18, 19, 13, 1, 19, 15, 14,-1]
flag = ""
# print(len(numbers))
for i in numbers:
    if i == 0 :
        flag+= '{'
    elif i == -1 :
        flag+= '}'
    else:
        flag += key[i-1]
    
print(flag)
# print("P : ",ord('P') % 26)
# print(ord('I') % 26)
# print(ord('C'))
# print(ord('O'))
# print(ord('C'))
# print(ord('T'))
# print(ord('F'))
