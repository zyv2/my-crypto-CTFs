
lookup1 = "\n \"#()*+/1:=[]abcdefghijklmnopqrstuvwxyz"
lookup2 = "ABCDEFGHIJKLMNOPQRSTabcdefghijklmnopqrst"

file = "ciphertext"
with open(file, 'r') as f:
  enc_tetx = f.readline()

print(enc_tetx)


# cur - prev mod 40 = out_index



def decoder(enc_text):
    flag = ""
    prev = 0
    for char in enc_text:
       out_index = lookup2.index(char)
       curr = out_index + prev
       pt = lookup1[curr % 40]
       prev = curr
       flag+=pt
    return flag

flag = decoder(enc_tetx)

print(f"flag : {flag}")


