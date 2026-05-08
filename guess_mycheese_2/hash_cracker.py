import hashlib
import time
from pwn import *
encoding_formats = ["utf-8", "utf-16-le", "utf-16-be", "latin-1"]


def all_capital(s):
    return s.upper()

def all_small(s):
    return s.lower()

def original(s):
    return s

case_transformations = {
        "original": original,
        "lower": all_small,
        "upper": all_capital,
}


def hash_salt_bruter(filename, secret_cheese):

    for enc in encoding_formats:

        with open(filename, 'r') as f:
            for line in (f.readlines()):
                possible_cheese = line.strip()

                for name, case_func in case_transformations.items():

                    formatted_cheese = case_func(possible_cheese)
                    encoded_cheese = formatted_cheese.encode(enc)
                    for i in range(256):
                        salt_table_bytes = bytes([i])
                        salt_table_str = format(i, "02x")

                        salted_cheese = (formatted_cheese + salt_table_str).encode(enc)
                        hashed_cheese = hashlib.sha256(salted_cheese).hexdigest()

                        if hashed_cheese == secret_cheese:
                            print(f"found match (append salt) [{salt_table_str}] : {formatted_cheese} encoded with {enc}")
                            return encoded_cheese, salt_table_str
                        else:

                            salted_cheese = (encoded_cheese + salt_table_bytes)
                            hashed_cheese = hashlib.sha256(salted_cheese).hexdigest()
                            if hashed_cheese == secret_cheese:
                                print(f"found hash (append salt) --raw [{salt_table_bytes}] : {formatted_cheese} encoded with {enc}")
                                return encoded_cheese, salt_table_bytes


                        salted_cheese = (salt_table_str + formatted_cheese).encode(enc)
                        hashed_cheese = hashlib.sha256(salted_cheese).hexdigest()

                        if hashed_cheese == secret_cheese:
                            print(f"found hash (prepend salt) [{salt_table_str}] : {formatted_cheese} encoded with {enc}")
                            return formatted_cheese, salt_table_str
                        else:

                            salted_cheese = (salt_table_bytes + encoded_cheese)
                            hashed_cheese = hashlib.sha256(salted_cheese).hexdigest()
                            if hashed_cheese == secret_cheese:
                                print(f"found hash (prepend salt) --raw [{salt_table_bytes}] : {formatted_cheese} encoded with {enc}")
                                return encoded_cheese, salt_table_bytes
                        

                        for index in range(len(formatted_cheese)+1):
                            canidate = formatted_cheese[:index] + salt_table_str + formatted_cheese[index:]
                            hashed_cheese = hashlib.sha256(canidate.encode(enc)).hexdigest()
                            if hashed_cheese == secret_cheese:
                                print(f"found hash (suffix salt) at index {index} [{salt_table_str}] : {formatted_cheese} encoded with {enc}")
                                return encoded_cheese, salt_table_str
                            


                        for index in range(len(encoded_cheese)+1):
                            canidate = encoded_cheese[:index] + salt_table_bytes + encoded_cheese[index:]
                            hashed_cheese = hashlib.sha256(canidate).hexdigest()
                            if hashed_cheese == secret_cheese:
                                print(f"found hash (suffix salt) --raw at index {index} [{salt_table_bytes}] : {formatted_cheese} encoded with {enc}")
                                return encoded_cheese, salt_table_bytes
                        
    print("not found")
    return None

p = remote("verbal-sleep.picoctf.net", 64979)
p.recv()

p.sendline(b'g')
p.recvuntil(b'encrypted cheese:')

secret_cheese_hash = p.recvline().strip().decode()

filen = "cheese_list.txt"

start_time = time.time()
cheese_name, salt= hash_salt_bruter(filen, secret_cheese_hash)
end_time   = time.time()


p.recvuntil(b'my cheese?')
p.sendline(cheese_name)

p.recvuntil(b's my salt?')
p.sendline(salt.hex().encode())
p.recvuntil(b'MUNCH.............')
p.recvline()
p.recvline()
p.recvline()
p.recvuntil(b's the password to the cloning room:')
flag = p.recvline().strip().decode()
print("flag : ",flag)

print("time taken : ", end_time - start_time)
## rainbow table try --failed
# for salt in salt_table:

#     with open('cheese_list.txt', 'r') as f:
        
#         for cheese in f.readlines():
#             cheese = cheese.strip().encode() + bytes(salt.encode()) 
#             hash_cheese = hashlib.sha256(cheese).hexdigest()

#             if(hash_cheese == secret_cheese):
#                 print(f"{cheese} is the one!!")
#                 exit(0)

# def hash(cheese):
#     return hashlib.sha256(cheese).hexdigest()

# def salt_it(cheese, salt, pre=False):
#     if pre:
#         return bytes(salt[2:].encode()) + cheese.strip().encode()
#     else:
#         return cheese.strip().encode() + bytes(salt[2:].encode())

# def reduction(cheese):
#     return cheese[:6]

# def table(wordlist, chain_len, out_table, pre):
#     for salt in salt_table:

#         with open(wordlist, 'r') as f:
            
#             for cheese in f.readlines():
#                 cheese = salt_it(cheese, salt, pre) 
#                 hash_cheese = hash(cheese)
#                 hashed_cheese2 = hash_cheese
                
#                 for _ in range(chain_len):
#                     cheese2 = reduction(hashed_cheese2)
#                     salted_cheese = salt_it(cheese2, salt, pre)
#                     hashed_cheese2 = hash(salted_cheese)                    

#                 with open(out_table, 'a') as w:
#                     # Format: start_word:salt:end_hash|reduced1:hash1,reduced2:hash2,...
#                     entry = f"{cheese.decode()}:{salt}:{hash_cheese}"
#                     entry += f"/{cheese2}:{hashed_cheese2}"
#                     w.write(entry + "\n")

# def crack_password(target_hash, rainbow_table, chain_length, salt_flag=False):
#     # Step 1: Check if target_hash is directly an endpoint
#     with open(rainbow_table, 'r') as t:

#         for chain in t.readlines():
#             start = chain.split('/')[0].split(':')[0]
#             salt  = chain.split('/')[0].split(':')[1]
#             end   = chain.split('/')[1].split(':')[1]
#             if end == target_hash:
#                 # Recompute the chain to find the password
#                 current = salt_it(start, salt, salt_flag)
#                 for _ in range(chain_length):
#                     hashed = hash(current)
#                     if hashed == target_hash:
#                         return current  # Found the password!
#                     current = reduction(hashed)
        
#         # Step 2: If not, walk the chain to find a matching endpoint
#         current_hash = target_hash
#         for _ in range(chain_length):
#             possible_password = reduction(current_hash)
#             possible_hash = hash(possible_password.encode())
            
#             # Check if this new hash matches any endpoint
#             for chain in t.readlines():
#                 start = chain.split(',')[0].split(':')[0]
#                 salt  = chain.split(',')[0].split(':')[1]
#                 end   = chain.split(',')[1].split(':')[1]
#                 if end == possible_hash:
#                     # Recompute this chain to find the password
#                     current = start
#                     for _ in range(chain_length):
#                         hashed = hash(current)
#                         if hashed == target_hash:
#                             return current  # Found it!
#                         current = reduction(hashed)
            
#             current_hash = possible_hash
        
#         return None  # Password not found
# length = 3
# suffix_table  = "suf_rain_table.txt"
# prefix_table  = "pre_rain_table.txt"

# table("cheese_list.txt", length, prefix_table, True)
# table("cheese_list.txt", length, suffix_table, False)

# pre_res = crack_password(secret_cheese, prefix_table, length)
# suf_res = crack_password(secret_cheese, suffix_table, length)
# if pre_res == None:
#     print("not found in pre")
# else:
#     print("Found ",pre_res)

# if suf_res == None:
#     print("not found in suffix")
# else:
#     print("Found ",suf_res)