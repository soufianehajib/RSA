from PublicKey import PublicKey
from sympy import  randprime 
from Privatekey import Privatekey
from Encrypte import Encrypte
from Decrypte import Decrypte

# first we need to create prime number 
p = randprime(100,500) # 389
q = randprime(10,20) 
n = p * q   # 17 
euler = (p-1)*(q-1)
publickey = PublicKey(euler)
print(publickey.exponent() ,389*17)


privatekey = Privatekey(euler ,publickey.exponent())
print(privatekey.exponentPrivate())

encrypte = Encrypte("file" ,publickey.exponent(),n)
encrypte.encrypte()


decrypted = Decrypte("file.encrypted" ,privatekey.exponentPrivate(),n)
decrypted.decrypte()