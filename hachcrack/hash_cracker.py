import hashlib

secet_hash = "916e8c4f79b25028c9e467f1eb8eee6d6bbdff965f9928310ad30a8d88697745"
test_hash = hashlib.sha256(b"hello").hexdigest()

with open("passwordlist.txt", 'r') as passwords:
    for passw in passwords:
        passw = passw.strip()
        passw_bytes = passw.encode("utf-8")
        hash_pass = hashlib.sha256(passw_bytes).hexdigest()
        if hash_pass == secet_hash:
            print(f"Found hash !! {passw}")
        else:
            pass

print(secet_hash)
print(test_hash)