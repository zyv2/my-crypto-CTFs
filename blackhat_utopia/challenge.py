#!/usr/bin/env python3
#
# BlackHat MEA 2024 CTF Qualifiers
#
# [Easy] Crypto - Trypanophobia
#

# Native imports
import os, json, hashlib

# Non-native imports
from Crypto.Util.number import getPrime, isPrime, inverse, GCD     # pip install pycryptodome

# Flag import
FLAG ='DYN_FLAG'+ r'BHFlagY{506f6c796d65726f5761734865726521}'
if isinstance(FLAG, str):
    FLAG = FLAG.encode()


# Functions & Classes
class RSAKey:
    def __init__(self):
        self.public = None
        self.private = None
        
    @staticmethod
    def new():
        p = getPrime(1024)
        while True:
            q = getPrime(1024)
            f = (p - 1) * (q - 1)
            if GCD(f, 0x10001) == 1:
                break
        key = RSAKey()
        key.public = {
            'e' : 0x10001
        }
        key.private = {
            'p' : [p, q]
        }
        key.update()
        return key
    
    def update(self):
        self.public['n'] = 1
        self.private['f'] = 1
        for p in self.private['p']:
            self.public['n'] *= p
            self.private['f'] *= (p - 1)
        self.private['d'] = inverse(self.public['e'], self.private['f'])

    def pad(self, x):
        y = int(hashlib.sha256(str(set(self.private['p'])).encode()).hexdigest(), 16)
        while x < self.public['n']:
            x *= y
        x //= y
        return x
        
    def encrypt(self, x):
        if 0 < x < self.public['n']:
            return pow(self.pad(x), self.public['e'], self.public['n'])
        else:
            return 0


# Challenge set-up
HDR = """|
|  ┏┳┓              ┓   ┓ •
|   ┃ ┏┓┓┏┏┓┏┓┏┓┏┓┏┓┣┓┏┓┣┓┓┏┓
|   ┻ ┛ ┗┫┣┛┗┻┛┗┗┛┣┛┛┗┗┛┗┛┗┗┻
|        ┛┛       ┛"""
print(HDR)

ourKey = RSAKey.new()


# Server loop
TUI = "|\n|  Menu:\n|    [A]dd a key\n|    [E]ncrypt flag\n|    [Q]uit\n|"

while True:
    try:

        print(TUI)
        choice = input("|  > ").lower()

        if choice == 'q':
            print('|\n|  [~] Goodbye ~ !\n|')
            break
        
        elif choice == 'a':
            # {"p": 123, "q": 456}
            uin = json.loads(input("|  > (JSON) "))
            assert uin.keys() == {'p', 'q'}
            if all([
                isPrime(uin['p']), isPrime(uin['q']),
                len(bin(uin['p'])) == 1024 + 2,
                len(bin(uin['q'])) == 1024 + 2
            ]): 
                
                print('='*100)
                print('p', ourKey.private['p'][0])
                print('q', ourKey.private['p'][1])
                
                ourKey.private['p'] += [uin['p'], uin['q']] # change values to the new key added by user
                old_phi_n = ourKey.private['f']
                ourKey.update()
                print('='*100)
                print('p2', ourKey.private['p'][2])
                print('q2', ourKey.private['p'][3])
                print('='*100)
                print('new phi(n) = ', ourKey.private['f'])
                print('='*100)
                print('old phi(n) = ', old_phi_n)
                if ourKey.private['f']//(ourKey.private['p'][2] * ourKey.private['p'][3]) == old_phi_n:
                    print('True')
                print('GCD of new phi(n)',GCD(ourKey.private['f'], 0x10001))
                print('GCD of old phi(n)',GCD(old_phi_n, 0x10001))
            else:
                print('|  [!] Invalid primes.')
                print(len(bin(uin['p'])), isPrime(uin['p']))
                print(len(bin(uin['q'])), isPrime(uin['q']))

        elif choice == 'e':
            enc = ourKey.encrypt(int.from_bytes(FLAG, 'big'))
            print(f'|  Flag = {enc}')

        else:
            print('|  [!] Invalid choice.')

    except KeyboardInterrupt:
        print('\n|\n|  [~] Goodbye ~ !\n|')
        break

    except Exception as e:
        print('|  [!] ERROR :: {}'.format(e))



# 0x2ec7b303934fc50b05d72867423e4e0315ebef136c0097db480e5bcf996ec298479c15b7468a76646565f796c1c42afeaceb3eacbb2b6e5dc30f5ea0e417b15f13ac9e6325767c5a2ea51eed6de6dbcc8c4f2ffbcb7347d339b317303f89dd33f23ef8b295d68c6725c3ea4a59f176f0637a4effad70959a553b84999fd4f6ecc7b97481fa850cac0c8503f4eee09df4ae51ee153e121cdb57702d85edf1354afbec3b0059935a1792974504ecf464520331a2e0dc2cb2eacb08d0c51e49bb32b3c069a5c80ff1420944584cf83aacf3cf4f145e16d7e0926aea74836177a6810554af4c1866eaa148b6accf7e12dd2346ce84569980bc6d5aa302a5c2788a54